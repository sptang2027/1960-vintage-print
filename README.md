<div align="center">

<img src="assets/readme/hero.svg" alt="1960 Prints (1960-vintage-print) — 1960s–70s American Vintage Illustrated Prints Skill" width="100%" />

<p>
  <a href="https://github.com/sptang2027/1960-vintage-print/stargazers"><img src="https://img.shields.io/github/stars/sptang2027/1960-vintage-print?style=flat&color=1F7EBE" alt="GitHub Stars" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-132538?style=flat" alt="MIT License" /></a>
</p>

</div>

# 1960 Prints / `1960-vintage-print`

把人像、合影、旅行、街拍、公路或日常照片，重绘成一张 **1960s–70s 美式复古典藏画报**。

告别千篇一律的旧纸滤镜与 AI 塑料脸：每次生成都会先读懂照片本身的主体、光线与构图势能，再自由组合画幅比例、装帧排版、刊头字体、复古油墨配色与印刷细节，同时保真真实人物神态、现场文字，并将照片的**真实拍摄日期**自然化为画报出刊刊期。

## 安装

### 一键安装（推荐）

```bash
npx skills add sptang2027/1960-vintage-print
```

### 手动克隆

```bash
# Antigravity / 通用 Agents
git clone https://github.com/sptang2027/1960-vintage-print.git \
  ~/.agents/skills/1960-vintage-print

# Codex
git clone https://github.com/sptang2027/1960-vintage-print.git \
  ~/.codex/skills/1960-vintage-print

# Claude Code
git clone https://github.com/sptang2027/1960-vintage-print.git \
  ~/.claude/skills/1960-vintage-print
```

## 使用方式

直接在对话中上传任意一张照片：

```text
用 1960-vintage-print 把这张照片做成美式复古典藏画报
```

也可以顺带给出标题、真实拍摄日期或一句想印在画报上的短句：

```text
用 1960-vintage-print 做复古画报，主标写 WESTBOUND，拍摄日期 2024-10-12
```

- **看图自由创作**：按每张照片的画面张力灵活匹配横幅、竖版、方形等经典印刷比例与版式，自由混搭边框、刊头、角标、分镜与徽章元素，绝不套用固定相框。
- **保真人物与记忆**：严格保持真实成人头身比例与五官神似度，现场可辨招牌文字逐字保留，真实拍摄日期排作出版刊期。
- **模型无关、零额外配置**：默认调用当前 Agent 环境的原生生图能力，也支持通过本地可选配置接入自定义生图工具。

## 效果案例

以下展示图仅用于本仓库效果对照，原照片均已去除元数据，不参与生成参考，也不会限制实际生成样式。

| 原照片 | 生成画报 |
| :---: | :---: |
| <img src="assets/examples/01-danxia-source.jpg" width="260" alt="Source photo 01"> | <img src="assets/examples/01-danxia-print.jpg" width="440" alt="1960 Prints output 01"> |
| <img src="assets/examples/02-sunlit-drift-source.jpg" width="260" alt="Source photo 02"> | <img src="assets/examples/02-sunlit-drift-print.jpg" width="500" alt="1960 Prints output 02"> |
| <img src="assets/examples/03-iron-and-chrome-source.jpg" width="240" alt="Source photo 03"> | <img src="assets/examples/03-iron-and-chrome-print.jpg" width="320" alt="1960 Prints output 03"> |
| <img src="assets/examples/04-westbound-source.jpg" width="260" alt="Source photo 04"> | <img src="assets/examples/04-westbound-print.jpg" width="480" alt="1960 Prints output 04"> |
| <img src="assets/examples/05-red-frontier-source.jpg" width="260" alt="Source photo 05"> | <img src="assets/examples/05-red-frontier-print.jpg" width="500" alt="1960 Prints output 05"> |
| <img src="assets/examples/06-sub-zero-source.jpg" width="260" alt="Source photo 06"> | <img src="assets/examples/06-sub-zero-print.jpg" width="460" alt="1960 Prints output 06"> |
| <img src="assets/examples/07-rush-hour-source.jpg" width="240" alt="Source photo 07"> | <img src="assets/examples/07-rush-hour-print.jpg" width="360" alt="1960 Prints output 07"> |
| <img src="assets/examples/08-outpost-zero-source.jpg" width="260" alt="Source photo 08"> | <img src="assets/examples/08-outpost-zero-print.jpg" width="480" alt="1960 Prints output 08"> |
| <img src="assets/examples/09-highland-passage-source.jpg" width="240" alt="Source photo 09"> | <img src="assets/examples/09-highland-passage-print.jpg" width="350" alt="1960 Prints output 09"> |

## 目录

```text
1960-vintage-print/
├── SKILL.md            # 主流程与交付核验规则
├── agents/openai.yaml  # Skill 元数据
├── references/         # 印刷版式、墨线网点与排印规范
├── scripts/            # 零依赖配方采样脚本
└── assets/examples/    # README 展示对照（不参与生成参考）
```

## 开源协议

基于 [MIT License](LICENSE) 开源。示例中的人物照片与成片仅用于本仓库展示，请勿用于未经授权的再发布。
