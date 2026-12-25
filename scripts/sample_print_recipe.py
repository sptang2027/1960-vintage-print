#!/usr/bin/env python3
"""Zero-dependency recipe sampler for 1960-vintage-print (1960 Prints).

Draws cohesive, non-repeating 1960s-70s American Vintage Illustrated Print
combinations across:
  - 8 print layout archetypes (A1-A8)
  - 3 ink/halftone lighting moods (R4a/R4b/R4c)
  - 4 masthead lettering systems (M1-M4)
  - Scene-adaptive corner emblems & 1960s retro-futuristic micro-ornaments
  - Real photo date formatting into authentic print issue metadata
"""

from __future__ import annotations

import argparse
import datetime
import json
import random
import sys

MONTH_ABBR = [
    "",
    "JAN",
    "FEB",
    "MAR",
    "APR",
    "MAY",
    "JUN",
    "JUL",
    "AUG",
    "SEP",
    "OCT",
    "NOV",
    "DEC",
]

ARCHETYPES = [
    {
        "id": "A1",
        "name": "单行本角标封面（Classic Newsstand Corner-Box Print）",
        "orientations": ["horizontal", "vertical", "square"],
        "moods": ["daylight", "high_energy"],
        "preferred_types": ["M1", "M4"],
        "layout_spec": "微暖新闻纸外白边(#F3EAD8) + 利落纯黑外框；左上矩形分隔角标盒（上方 12¢ 与真实刊期/NO.60，下方题材定制双色小图标）；顶部留白区大气复古主刊头 + 单行副标条；右下角小巧出版印章（HALFTONE PRESS）。",
        "date_style": "corner_box",
    },
    {
        "id": "A2",
        "name": "斜轴冒险刊头与对角劈分版（Diagonal Action & Split-Axis Print｜非对称）",
        "orientations": ["horizontal", "vertical", "free"],
        "moods": ["daylight", "high_energy"],
        "preferred_types": ["M1", "M2"],
        "layout_spec": "打破居中对称！主角果断推至左 1/3 或右 1/3（可拉近中近景），另一侧与上方沿 12°–18° 对角斜轴排巨型错落刊头 + 斜切撞色标语带 + 真实日期丝带，背景配斜切几何色块或极细轨道弧。",
        "date_style": "ribbon",
    },
    {
        "id": "A3",
        "name": "1960s 宽银幕大堂卡（Widescreen Lobby Card）",
        "orientations": ["horizontal"],
        "moods": ["daylight", "night_moody", "high_energy"],
        "preferred_types": ["M2", "M4"],
        "layout_spec": "横版专属！四周精致画廊奶油纸白边（底部加宽为独立信息栏），主画面完整饱满不压大字；底部信息栏三段式：左侧奶油珐琅圆形题材徽章 + 中央利落复古主标与真实出刊日期 + 右侧经典梯形宽银幕角标（PRESENTED IN HALFTONE-VISION）。",
        "date_style": "lobby_bar",
    },
    {
        "id": "A4",
        "name": "瑞士画报侧栏分镜特刊（Asymmetric Editorial Sidebar & Panel-Inset｜非对称）",
        "orientations": ["horizontal", "vertical", "free"],
        "moods": ["daylight", "night_moody", "high_energy"],
        "preferred_types": ["M1", "M3"],
        "layout_spec": "70% : 30% 非对称双栏画报！主画幅占一侧 70%（可满出血），另一侧 30% 暖奶油信息侧栏纵向叠放刊头/竖排大字 + 1–2 个细黑框局部特写小分镜格 + 暖黄/奶油旁白注释框 + 真实刊期与编号。",
        "date_style": "corner_box",
    },
    {
        "id": "A5",
        "name": "立体破框与竖排大字特辑（Break-the-Header / Vertical Masthead｜非对称）",
        "orientations": ["vertical", "square", "free"],
        "moods": ["daylight", "high_energy"],
        "preferred_types": ["M3", "M4"],
        "layout_spec": "竖版/方图（极鼓励把横图重裁拉近成 3:4 竖版画报）！采用顶部偏心色带刊头配主体强势破框压字 10%–18%，或左侧通栏巨型竖排刊头直贯上下配右侧 75% 偏心主画面与右下标语带。",
        "date_style": "round_seal",
    },
    {
        "id": "A6",
        "name": "索尔·巴斯极简非对称典藏版（Saul Bass × Space-Age Geometric｜非对称）",
        "orientations": ["horizontal", "vertical", "square", "free"],
        "moods": ["daylight", "night_moody", "high_energy"],
        "preferred_types": ["M2"],
        "layout_spec": "大胆非对称大色块、斜切梯形或 L 形负空间色带重塑整张画面；主角以极强重墨影块压在黄金分割偏心位，巨幅负空间里错位排布一大一小太空时代窄高标语、双线镂空副标与单枚四芒星。",
        "date_style": "ribbon",
    },
    {
        "id": "A7",
        "name": "典藏年鉴双框纪念版（Double-Rule Collector's Annual）",
        "orientations": ["horizontal", "vertical", "square"],
        "moods": ["daylight"],
        "preferred_types": ["M4", "M3"],
        "layout_spec": "暖象牙画册纸底 + 一粗一细双层纯黑精致画框（四角微切角或复古圆角）；顶部框线上方居中置优雅画报主标配星点短横线；底部中央压框嵌一枚弧框电视盾牌形出刊日期章。",
        "date_style": "shield_seal",
    },
    {
        "id": "A8",
        "name": "暗夜青铜高反差版（Bronze Age Moody Print）",
        "orientations": ["horizontal", "vertical", "square"],
        "moods": ["night_moody"],
        "preferred_types": ["M1", "M2"],
        "layout_spec": "哑光午夜靛蓝(#0D202F)或深炭黑外框配奶油白内细线框；刊头采用暖奶油或复古砖橙反白立体字；主画面拉高重墨实黑影块至 35%–45%，以清晰半调网点衔接深蓝暗场与暖琥珀灯光，底部细框标真实刊期。",
        "date_style": "shield_seal",
    },
]

INK_MOODS = {
    "daylight": {
        "id": "R4a",
        "name": "白昼旧报清雅重墨版（Silver Age Newsprint & Bold Ink）",
        "spec": "微暖新闻纸底 + 粗细顿挫蘸水笔纯黑墨线 + 25%–32% 果断实黑影块 + 精准平行排线 + 清晰可见 CMYK 半调网点 + 吸墨感复古油墨平涂（跟随原图真实色调）",
    },
    "night_moody": {
        "id": "R4b",
        "name": "暗夜青铜高反差版（Bronze Age Moody Halftone）",
        "spec": "35%–45% 重墨实黑阴影块 + 锐利亮边高光切线 + 浓烈可见 CMYK 半调网点 + 哑光深靛蓝/钢青暗场对撞复古砖红与暖琥珀灯光",
    },
    "high_energy": {
        "id": "R4c",
        "name": "科比高能波普错版（Kirby High-Energy Offset Pop）",
        "spec": "爆发力粗黑毛笔轮廓 + 适度干刷飞白速度线 + 粗细交错半调网点 + 大胆四色胶印套色与轻微 CMYK 套印偏移张力",
    },
}

MASTHEAD_TYPES = {
    "M1": {
        "id": "M1",
        "name": "经典立体挤出美漫大刊头",
        "spec": "饱满复古手绘粗体块字 + 厚实纯黑 3D 立体投影 + 细腻奶油内高光，搭配规整无衬线副标框",
    },
    "M2": {
        "id": "M2",
        "name": "太空时代窄高斜体主标",
        "spec": "8°–10° 微右倾窄高几何字 + 干净细横线 + 放宽字距双线镂空副标（Condor × Inline 韵味）",
    },
    "M3": {
        "id": "M3",
        "name": "折纸风琴错落色块刊头",
        "spec": "每个字装进交替上下微倾的双色折纸色块里，中英文均极出彩，配瘦长细线副标",
    },
    "M4": {
        "id": "M4",
        "name": "典藏报刊粗衬线 / 弧框盾牌花字",
        "spec": "高反差 60s 黄金画报粗衬线或微跳动弧框复古花字，端庄舒朗、出版收藏感强",
    },
}

EMBLEMS_BY_SCENE = {
    "road_desert": [
        "极简双色太阳四芒罗盘徽章",
        "复古洲际公路盾牌小图标",
        "极简落日弧线与地平线双色圆徽",
    ],
    "mountain_nature": [
        "几何双峰与太阳弧线圆徽",
        "复古松枝与四芒星双色印章",
        "中世纪极简山谷线条徽标",
    ],
    "city_street": [
        "1960s 几何摩天楼剪影小徽章",
        "复古旁轴相机取景框线徽",
        "流线拱桥与细轨道弧圆徽",
    ],
    "portrait_group": [
        "负空间四芒星奶油珐琅圆徽",
        "双星交汇原子环小徽章",
        "复古镜头光圈几何双色章",
    ],
    "coast_lake": [
        "极简条纹灯塔双色圆徽",
        "半圆落日与三道几何海浪徽",
        "复古航海罗盘星标小徽章",
    ],
    "indoor_food": [
        "复古星芒餐具/杯盏几何线徽",
        "黑胶唱片与弧线星点圆徽",
        "中世纪拱窗暖灯极简小标",
    ],
    "night_mood": [
        "新月与单条行星轨道环徽章",
        "复古剧场聚光灯束圆徽",
        "双线几何灯箱星芒印章",
    ],
}

RETRO_MICRO_ORNAMENTS = [
    "在边角留白处克制点缀 1 枚细锐负空间四芒星（4-point starburst）",
    "用单条极细 1960s 行星轨道弧线轻巧收束角标或标题边缘",
    "底部/角落使用梯形细框宽银幕角标（PRESENTED IN HALFTONE-VISION）或复古弧框电视盾牌框",
    "出版小印章采用干净奶油珐琅圆章或简洁矩形双细线框（HALFTONE PRESS / VINTAGE PRINT）",
]

MODULAR_REMIX_TWISTS = [
    "跨原型混搭灵感：可借用双细黑线内框（A7）收束边缘，同时保留当前主骨架的偏心留白与大刊头",
    "跨原型混搭灵感：可在留白角切入 1 个细黑框局部特写小分镜（A4 语法），放大呼应原照片最动人的手势、眼神或标志细节",
    "跨原型混搭灵感：可把主标题一侧微微破框压过人物或建筑最高点 10%–14%（A5 语法），拉出立体层次",
    "跨原型混搭灵感：可加一条利落斜切单阶漆撞色标语带或真实日期丝带（A2/A6 语法），打破画面平直感",
    "跨原型混搭灵感：可把外白边换成哑光深午夜靛蓝或暖炭黑厚边配反白刊头（A8 语法），适合高反差或暗调画面",
    "跨原型混搭灵感：可把出刊日期做成奶油珐琅圆徽或弧框电视盾牌章（A3/A7 语法），替代普通纯文字排期",
]

RECOMPOSITION_MOVES = {
    "A1": [
        ("3:4", "经典报摊竖版画报：拉近中近景突出人物与主地标体量，顶部留出 28%–34% 开阔天空，主标题左对齐微偏置并与左上角标盒紧密咬合"),
        ("2:3", "美式单页电影海报比例：大胆拉开纵深，人物略偏下 1/3，上方大幅天空铺开粗体大刊头与单行副标条"),
        ("3:2", "经典横版角标封面：保留开阔横景，左上角标盒与顶部厚重立体刊头形成经典美式单行本张力"),
    ],
    "A2": [
        ("21:9", "21:9 美式 24-Sheet 宽幅广告牌（106×234 英寸制式）：把原本居中的主角果断推向右侧 1/3，左侧与左上沿 14° 斜轴铺开巨型错落刊头、撞色标语带与日期丝带"),
        ("2:3", "2:3 美式 One-Sheet 单页电影海报：将人物推向画面左下 1/3 并微仰拍拉近，右上方大斜角铺开主标题、真实日期丝带与斜切单阶漆色块"),
        ("4:3", "4:3 英国 Quad 艺术横版海报：人物偏左 1/3，右侧大面积斜切色带与 12° 上扬主标形成强烈画廊张力"),
    ],
    "A3": [
        ("4:3", "4:3 经典美式 Lobby Card 大堂卡（11×14 英寸制式）：画廊奶油双框完整保留画面呼吸感，底部三段式信息栏配圆徽、主标与梯形 HALFTONE-VISION 角标"),
        ("3:2", "3:2 宽幅影院大堂卡：舒朗双黑线外框 + 底部三段式专业印刷信息栏"),
        ("21:9", "21:9 24-Sheet 宽幅影院横幅大堂卡：人物偏置左 38% 黄金位，右侧延展辽阔地平线，底部三段式信息栏收束全局"),
    ],
    "A4": [
        ("21:9", "21:9 24-Sheet 宽幅 70:30 瑞士侧栏画报：左侧 70% 展开偏心重绘主景，右侧 30% 暖奶油信息栏纵向叠放刊头、2 个真实局部特写分镜与旁白框"),
        ("4:3", "4:3 Half-Sheet 瑞士画报双栏内页：左侧 68% 重绘主画面，右侧 32% 信息侧栏排刊头、1–2 个细黑框局部特写插格与真实日期"),
        ("9:16", "9:16 美式 Insert 竖长条分镜插页卡（14×36 英寸制式）：上方 64% 主画面，下方左侧嵌 1 个真实局部特写分镜、右侧排错落大字与旁白注释框"),
    ],
    "A5": [
        ("2:3", "2:3 One-Sheet 杂志破框封面：大胆拉近人物中近景，人物头顶或核心轮廓强势破框压过顶部巨型双色刊头下沿 12%–16%"),
        ("9:16", "9:16 美式 Insert 竖长条先锋画报（14×36 英寸制式）：最左侧 24% 设通栏巨型竖排刊头直贯上下，右侧 76% 展开偏心重墨主画面与右下斜切标语条"),
        ("3:4", "3:4 经典美式画报特辑：顶部偏心色带刊头配圆形刊期章，主体人物中近景微微破框压字"),
    ],
    "A6": [
        ("21:9", "21:9 24-Sheet 索尔·巴斯极简宽幅广告牌：斜切单阶漆大色带劈开画面，主体重墨压在右下 1/3，左侧巨幅负空间错位排布太空斜体大小标语与四芒星"),
        ("2:3", "2:3 One-Sheet 索尔·巴斯单页艺术海报：L 形非对称色带托起顶部与左侧错落标语，主体以强实黑影块压在右下黄金分割位"),
        ("1:1", "1:1 黑胶唱片封套（LP Sleeve）极简版：大胆双色斜切负空间几何构图，重墨主体偏置一侧，留出大片纯色呼吸区排太空细线标语"),
    ],
    "A7": [
        ("3:4", "3:4 暖象牙双框纪念画报：微调取景让主体落在黄金分割位，底部留出充足空间托举复古电视盾牌日期章"),
        ("1:1", "1:1 黑胶典藏双框纪念版：精致一粗一细双黑框配四角切角，顶标星点饰线与底部盾牌日期章端庄呼应"),
        ("3:2", "3:2 横版典藏年鉴双框版：宽幅双框裱装，主体居中微抬，底部压框嵌入盾牌日期章"),
    ],
    "A8": [
        ("21:9", "21:9 暗夜青铜宽银幕海报：哑光午夜靛蓝厚边，主角压在暗影一侧，反白巨型刊头错位浮在深邃夜空留白区"),
        ("2:3", "2:3 暗夜青铜单页电影海报：35%–45% 重墨实黑影块 + 锐利亮边高光，反白立体刊头压顶，戏剧张力拉满"),
        ("3:4", "3:4 暗夜情绪画报：深色外框配奶油细线框，偏心暗影构图突出暖琥珀光源与半调网点"),
    ],
}


def format_issue_date(raw_date: str, date_style: str) -> dict[str, str]:
    raw_date = raw_date.strip()
    if not raw_date:
        fallback = {
            "corner_box": "12¢ / NO. 60",
            "ribbon": "SPECIAL COLLECTOR EDITION",
            "lobby_bar": "COLLECTOR'S PRINT · NO. 60",
            "round_seal": "SPECIAL EDITION",
            "shield_seal": "ARCHIVE EDITION · NO. 60",
        }
        return {"has_real_date": "false", "display": fallback[date_style]}

    normalized = raw_date.replace(".", "-").replace("/", "-")
    try:
        dt = datetime.date.fromisoformat(normalized)
        yyyy = dt.strftime("%Y")
        yy = dt.strftime("%y")
        mm = dt.strftime("%m")
        dd = dt.strftime("%d")
        mon = MONTH_ABBR[dt.month]
        dot_full = f"{yyyy}.{mm}.{dd}"
        formats = {
            "corner_box": f"{mon} · {yyyy}（或 {yy}.{mm}）",
            "ribbon": f"ISSUE {dot_full}",
            "lobby_bar": f"RELEASED {dot_full}",
            "round_seal": f"{mon} {yyyy} · VOL.{yy}",
            "shield_seal": f"EDITION · {dot_full}",
        }
        return {"has_real_date": "true", "iso_date": dt.isoformat(), "display": formats[date_style]}
    except ValueError:
        return {"has_real_date": "true", "iso_date": raw_date, "display": f"EDITION · {raw_date}"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Sample a varied 1960-vintage-print recipe.")
    parser.add_argument("--orientation", choices=["horizontal", "vertical", "square", "free", "any"], default="free")
    parser.add_argument(
        "--scene",
        choices=[
            "road_desert",
            "mountain_nature",
            "city_street",
            "portrait_group",
            "coast_lake",
            "indoor_food",
            "night_mood",
            "auto",
        ],
        default="auto",
    )
    parser.add_argument("--mood", choices=["daylight", "night_moody", "high_energy", "auto"], default="auto")
    parser.add_argument("--date", default="", help="Actual photo date YYYY-MM-DD (leave empty if omitted)")
    parser.add_argument("--avoid", default="", help="Comma-separated archetype IDs to avoid, e.g. A1,A3")
    parser.add_argument("--seed", type=int, default=None, help="Optional deterministic seed")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    rng = random.Random(args.seed)
    avoid = {x.strip().upper() for x in args.avoid.split(",") if x.strip()}

    scene_key = args.scene if args.scene != "auto" else rng.choice(list(EMBLEMS_BY_SCENE.keys()))

    if args.mood == "auto":
        mood_key = "night_moody" if scene_key == "night_mood" else rng.choices(
            ["daylight", "high_energy", "night_moody"], weights=[0.68, 0.22, 0.10], k=1
        )[0]
    else:
        mood_key = args.mood

    candidates = [a for a in ARCHETYPES if a["id"] not in avoid] or list(ARCHETYPES)
    if args.orientation not in ("any", "free"):
        oriented = [a for a in candidates if args.orientation in a["orientations"]]
        if oriented:
            candidates = oriented
    elif args.orientation == "free":
        # Prefer bold asymmetric & free-aspect layouts by default (70% weight) so prints don't feel overly centered
        asymmetric = [a for a in candidates if a["id"] in {"A2", "A4", "A5", "A6", "A8"}]
        if asymmetric and rng.random() < 0.72:
            candidates = asymmetric

    mood_matched = [a for a in candidates if mood_key in a["moods"]]
    if mood_matched:
        candidates = mood_matched

    archetype = rng.choice(candidates)
    type_id = rng.choice(archetype["preferred_types"])
    emblem = rng.choice(EMBLEMS_BY_SCENE[scene_key])
    ornament = rng.choice(RETRO_MICRO_ORNAMENTS)
    remix_twist = rng.choice(MODULAR_REMIX_TWISTS)
    issue_date = format_issue_date(args.date, archetype["date_style"])

    move_pool = RECOMPOSITION_MOVES[archetype["id"]]
    if args.orientation == "horizontal":
        filtered = [m for m in move_pool if m[0] in {"21:9", "16:9", "3:2", "4:3"}]
        move_pool = filtered or move_pool
    elif args.orientation == "vertical":
        filtered = [m for m in move_pool if m[0] in {"2:3", "3:4", "9:16"}]
        move_pool = filtered or move_pool
    elif args.orientation == "square":
        filtered = [m for m in move_pool if m[0] == "1:1"]
        move_pool = filtered or move_pool

    target_aspect, recomposition = rng.choice(move_pool)

    result = {
        "skill": "1960-vintage-print",
        "archetype_id": archetype["id"],
        "archetype_name": archetype["name"],
        "target_aspect": target_aspect,
        "layout_spec": archetype["layout_spec"],
        "recomposition_move": recomposition,
        "ink_mood": INK_MOODS[mood_key],
        "masthead_typography": MASTHEAD_TYPES[type_id],
        "scene_key": scene_key,
        "corner_emblem": emblem,
        "retro_micro_ornament": ornament,
        "modular_remix_suggestion": remix_twist,
        "issue_date": issue_date,
        "creative_freedom_note": "8 套原型只是经典起手式，绝非只有 8 种固定成品；画幅骨架、装帧边框、刊头排布、印刷图形小件、墨线光影与色彩六大模块支持跨原型自由排列组合。请读懂用户照片本身的故事与构图势能，按需混搭（总视觉主角配件控制在 2–3 件不堆砌）并现创贴合照片主题的小徽标，严禁照抄示例成品。",
        "hard_rules": [
            "8 套原型与仓库示例仅为风格起点，严禁照抄示例成品的框线、角标或配色；每次须按当前照片内容灵活再创作",
            "以当前照片自身构图势能为最高依据：可大胆跨比例重塑（21:9 / 2:3 / 3:4 / 4:3 / 3:2 / 9:16 / 1:1）与偏心重构图，但不为求异而机械强套不合适的比例",
            "严格保真原照片人数、真实成人头身比例、五官神似度、动作穿搭与现场可辨文字；绝不凭空添加原图没有的科幻建筑或道具",
            "必须呈现粗细顿挫蘸水笔纯黑墨线、25%–45% 果断实黑阴影块、平行排线与清晰可见的复古 CMYK 半调网点，彻底概括碎石等照片噪点",
            "严禁光滑 AI 塑料脸、日漫/韩漫二次元画风、Q 版大头畸变、发脏咖啡渍滤镜、侵权 IP 标志及篡改真实拍摄日期",
        ],
    }

    json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
