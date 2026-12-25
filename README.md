<div align="center">

<img src="assets/readme/hero.svg" alt="1960 Prints (1960-vintage-print) — 1960s–70s 美式复古典藏画报 Agent Skill" width="100%" />

<p>
  <a href="https://github.com/sptang2027/1960-vintage-print/stargazers"><img src="https://img.shields.io/github/stars/sptang2027/1960-vintage-print?style=flat&color=1F7EBE" alt="GitHub Stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-132538?style=flat" alt="MIT License" /></a>
  <img src="https://img.shields.io/badge/Archetypes-8_Print_Layouts-D94B2B?style=flat" alt="8 Print Layouts" />
</p>

</div>

**`1960-vintage-print`**（展示名：**`1960 Prints`**）是一个模型无关的 **Agent Skill**，能将你上传的任意真实照片（公路旅行、人物合影、街拍、建筑、风景或日常静物）重绘为 **1960s–70s 美式复古典藏画报**——采用有粗细顿挫的蘸水笔纯黑墨线、果断实黑阴影块（Spotted Blacks）、清晰可见的复古 CMYK 半调网点与干净微暖新闻纸肌理，将照片的**真实拍摄日期**化作画报出刊刊期，严格保真真人比例与神态，彻底告别 AI 塑料脸与日漫二次元感。

## 🖼️ 原图 vs. 成片对照

同一张戈壁公路实拍照片，可按画面势能自由创作风格迥异的 1960s–70s 美式印刷画报：

<table>
  <tr>
    <td align="center" valign="middle" width="50%">
      <img src="assets/examples/01-desert-suv-original.jpg" width="100%" alt="原照片：戈壁公路双人实拍" />
    </td>
    <td align="center" valign="middle" width="50%">
      <img src="assets/examples/01-desert-suv-westbound-A1.jpg" width="100%" alt="1960 Prints 成片：A1 单行本角标封面 WESTBOUND" />
    </td>
  </tr>
  <tr>
    <td align="center" valign="top" width="50%">
      <sub><strong>原照片</strong> · 实拍公路合影</sub>
    </td>
    <td align="center" valign="top" width="50%">
      <sub><strong>成片 · A1 单行本角标封面</strong>（<code>WESTBOUND</code>）</sub>
    </td>
  </tr>
  <tr>
    <td align="center" valign="middle" colspan="2">
      <img src="assets/examples/01-desert-suv-horizon-A3.jpg" width="100%" alt="1960 Prints 成片：A3 1960s 宽银幕大堂卡 DESERT HORIZON" />
    </td>
  </tr>
  <tr>
    <td align="center" valign="top" colspan="2">
      <sub><strong>同图多版式 · A3 1960s 宽银幕大堂卡</strong>（<code>DESERT HORIZON</code>）</sub>
    </td>
  </tr>
</table>

> 以上示例只呈现 1960s–70s 印刷笔触与部分模块组合，**绝非只有这几种固定套框**——8 套原型拆出的边框、刊头、角标、分镜、徽章与比例都可以按你的照片自由排列组合、随图现创。后续会陆续补齐更多题材与跨原型混搭的整齐对照案例。

## ✨ 核心特色

- **看图定比例，遵循 60–70 年代真实印刷制式**：不必机械复制原图长宽比，也不为了求异强行乱换比例；根据每张图的构图势能，顺势匹配当时真实的影院与出版制式——**`21:9` 美式 24-Sheet 广告牌、`9:16` 美式 Insert 竖长条插页卡、`2:3` 美式 One-Sheet 单页电影海报、`4:3 / 3:2` 影院大堂卡与英国 Quad、`3:4` 经典画报、`1:1` 黑胶唱片封套**。
- **8 套经典起手式 × 六大模块自由排列组合**：内置 `A1`–`A8` 涵盖 3 套经典平衡起手式与 5 套大胆非对称起手式，拆出「画幅骨架、装帧边框、刊头排布、印刷小件、墨线光影、原图自由色彩」六大模块——不同原型的元素可跨套混搭（如深靛蓝厚边 + 主体破框 + 局部特写分镜），并随照片主题现创专属小徽章，真正做到千图千面。
- **硬朗胶印工艺，真人神似零 AI 脸**：蘸水笔纯黑墨线 + 25%–45% 果断实黑阴影块 + 平行排线 + 复古 CMYK 半调网点 + 干净新闻纸纤维；人物严格保持真实成人头身比例与骨相神似，拒绝日漫二次元、Q 版大头畸变与脏污泥感做旧。
- **真实日期化作出刊刊期**：读取原照片真实拍摄日期或由你指定，优雅排成 `OCT · 2024`、`RELEASED 2024.10.12`、`VOL.25` 等出版刊期，绝不篡改成 `1960`；现场汉字/招牌逐字保真、不乱塞原图没有的科幻杂物。
- **模型无关，零 API Key 依赖**：默认直连当前 Agent 环境的原生生图能力（Antigravity、Codex、Claude Code、Cursor 等），也支持通过本地可选配置 `1960-vintage-print.local.md` 接入自定义生图工具。

## 📐 8 套经典版式起手式（`A1`–`A8`，各元素支持跨套自由混搭）

| 编号 | 版式名称 | 构图气质与特色 | 典型适用题材 |
| --- | --- | --- | --- |
| **`A1`** | 单行本角标封面 | 暖新闻纸白边 + 左上 `12¢ / 刊期 / 题材徽章` 角标盒 + 立体大刊头 | 公路、合影、百搭主力 |
| **`A2`** | 斜轴冒险刊头与对角劈分 | 非对称偏心三分位 + 12°–18° 斜轴巨型主标 + 撞色日期丝带 | 抓拍、公路、动感出行 |
| **`A3`** | 1960s 宽银幕大堂卡 | 画廊奶油双框完整保留画面 + 底部圆徽/主标/梯形宽银幕信息栏 | 大景风光、双人/群像横图 |
| **`A4`** | 瑞士画报侧栏分镜特刊 | 70:30 非对称双栏 + 1–2 个局部特写小分镜格 + 暖黄旁白注释框 | 纪实旅行、故事感细节 |
| **`A5`** | 立体破框与竖排大字特辑 | 顶部色带主体破框压字 10%–18%，或左侧通栏巨型竖排刊头 | 人物志、地标建筑、竖版封面 |
| **`A6`** | 索尔·巴斯极简非对称版 | 斜切单阶漆色带 + 强实黑剪影主体 + 太空窄高斜体标语与四芒星 | 极简建筑、情绪人像、艺术海报 |
| **`A7`** | 典藏年鉴双框纪念版 | 一粗一细双黑框 + 顶部星点饰线 + 底部复古电视盾牌出刊日期章 | 家庭合影、重要纪念日 |
| **`A8`** | 暗夜青铜高反差版 | 深午夜靛蓝 `#0D202F` 厚边 + 反白刊头 + 35%–45% 重墨实黑影块 | 夜景、雨天、逆光、灯光街景 |

## 🚀 快速安装

### 方式一：通过 `skills` CLI 一键安装（推荐）

```bash
npx skills add sptang2027/1960-vintage-print
```

### 方式二：直接发给你的本地 Agent 安装

把下面这句话复制发给 Antigravity / Claude Code / Codex / Cursor：

```text
请帮我安装 GitHub 仓库 https://github.com/sptang2027/1960-vintage-print 这个 Skill（可运行 npx skills add sptang2027/1960-vintage-print 或克隆到技能目录），安装完成后帮我用它把照片做成 1960s–70s 美式复古典藏画报。
```

### 方式三：手动克隆

```bash
# Antigravity / 通用 Agents
git clone https://github.com/sptang2027/1960-vintage-print.git ~/.agents/skills/1960-vintage-print

# Claude Code
git clone https://github.com/sptang2027/1960-vintage-print.git ~/.claude/skills/1960-vintage-print

# Codex
git clone https://github.com/sptang2027/1960-vintage-print.git ~/.codex/skills/1960-vintage-print
```

## 🎨 使用示例

直接上传一张照片自然对话即可：

```text
用 1960-vintage-print 把这张照片做成一张美式复古典藏画报
```

也可以带上自己的标题、真实拍摄日期、记忆短句或偏好的版式：

```text
用 1960-vintage-print 做复古画报，主标写 WESTBOUND，拍摄日期 2024-10-12，顺便在角落注释框里写一句「向西开进戈壁」
```

## 📦 仓库结构

```text
1960-vintage-print/
├── LICENSE                             # MIT 开源协议
├── README.md                           # 项目说明与前后对照展示
├── SKILL.md                            # Skill 核心工作流与质量核对规则
├── agents/
│   └── openai.yaml                     # OpenAI / Codex 技能展示元数据
├── assets/
│   ├── examples/                       # 原图与成片对照案例
│   └── readme/hero.svg                 # 仓库头图
├── references/
│   ├── print-archetypes.md             # 8 套画报版式原型、真实印刷比例与角标徽章库
│   ├── ink-color-and-type.md           # 蘸水笔墨线、半调网点、色彩与 4 套刊头字体
│   └── generation-and-qa.md            # 提示词组装、参考分工与交付前验收清单
└── scripts/
    └── sample_print_recipe.py          # 零依赖随机配方采样脚本
```

## 📄 开源协议

本项目基于 [MIT License](LICENSE) 开源。灵感致敬 1960s–70s 美式印刷出版物与 [vintage-travel-ticket](https://github.com/hongfamonvAI/vintage-travel-ticket) 的多原型随机配方思路，全部版式、笔触、脚本与视觉规范均为独立原创设计。
