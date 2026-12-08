# JX3 Liquid Glass UI Skill

面向《剑网3》QQ 机器人与前端出图场景的 **iOS 27 Liquid Glass** 设计规范 Agent Skill，内置 **22 门派 + 纯阳双心法（共 24 套）通透玻璃色板**、**全门派/心法官方图标映射**、**A / B / C 三套固定版式骨架模板**、**双层全景名片无边框嵌合算法** 与 **防 QQ 压糊的高密双列 Bento 排版**。同时支持 **前端（HTML/CSS + Playwright/Puppeteer）** 与 **Python Pillow** 双技术栈。

## 效果预览

> 以下均为使用 100% 脱敏虚构数据渲染的实拍标杆图，展示三套固定版式骨架、真实通透 Liquid Glass 折射、440px 喷砂门派大水印、42×42 玻璃托底官方徽印与防 QQ 压糊双列排版。

| 骨架 A · 七秀浅色属性大卡（`1604×1157` 零压头三栏） | 骨架 A · 刀宗深色双蓝属性大卡（`1604×1157` 通透玻璃） |
| :---: | :---: |
| ![七秀浅色属性大卡标杆](assets/previews/attr-light-qixiu.jpg) | ![刀宗深色双蓝属性大卡标杆](assets/previews/attr-dark-daozong.jpg) |

| 骨架 B · 深色门派全高名片全景背景（凌雪阁副本 CD） | 骨架 B · 浅色门派 Clear 清透玻璃（剑纯角色档案） |
| :---: | :---: |
| ![凌雪阁副本CD预览](assets/previews/raid-cd-dark-lingxue.jpg) | ![剑纯角色档案预览](assets/previews/role-detail-light-jianchun.jpg) |

| 骨架 B · 浅色门派资历全景诊断（七秀淡樱粉） | 骨架 B · 深色门派秘境资历缺口（万花暮紫） |
| :---: | :---: |
| ![七秀资历诊断预览](assets/previews/seniority-light-qixiu.jpg) | ![万花秘境缺口预览](assets/previews/dungeon-gap-dark-wanhua.jpg) |

| 骨架 B · 奇遇画卷多列图鉴（七秀） | 骨架 C · `1600px` 高密双列平衡 Bento 无损 PNG |
| :---: | :---: |
| ![七秀奇遇画卷预览](assets/previews/adventure-light-qixiu.jpg) | ![高密双列Bento预览](assets/previews/dense-bento-2col.png) |

## 三套固定版式骨架（按场景硬选，严禁在旧模板上只换颜色）

| 骨架 | 模板文件 | 适用场景 | 核心结构特征 |
| --- | --- | --- | --- |
| **骨架 A** | [templates/role-attribute-card.html](templates/role-attribute-card.html) | 角色属性 / 装分 / 装备 / 奇穴面板 | `1604×1157` 三栏无顶条压头；左 `0–523px` 纯开放立绘；右上轻区服行 + 42×42 玻璃托底徽印；中栏装分 + 2×2 玻璃子卡 + 440px 喷砂大水印；右栏双列 12 件装备零截断；底部其他属性 + 12 奇穴芯片 |
| **骨架 B** | [templates/role-card-demo.html](templates/role-card-demo.html) | 角色档案 / 副本 CD / 资历诊断 / 奇遇画卷 / 战绩 | `1440px` 全景名片背景（Layer 1 景深氛围底 + Layer 2 放大清晰主体 C2 渐隐）；左侧留 `440–480px` 护发冠视窗，右侧玻璃标题与 KPI 栈，下方双列 Bento 主区 |
| **骨架 C** | [templates/dense-bento-card.html](templates/dense-bento-card.html) | 万宝楼角色详情 / 全心法小药 / 20+ 项高密清单 | `1600px` 宽幅防 QQ 压糊；顶部 KPI 玻璃条 + 紧凑档案条 + 双列平衡 Bento 子卡（`H/W <= 2.2`）+ 中文词元边界换行，优先无损 PNG 输出 |

## 目录结构

```text
jx3-liquid-glass-ui/
├── SKILL.md                          # Agent Skill 主入口（选骨架硬规则、6 条反例红线、双栈流程与验收清单）
├── README.md                         # 本说明文档
├── assets/
│   └── previews/                     # 8 张 Light/Dark 属性大卡、全景名片与双列防压糊效果标杆图（全脱敏虚构数据）
├── references/
│   ├── layout-skeletons.md           # A / B / C 三套骨架精确像素分栏、三处官方 Icon 落位与反例禁忌表
│   ├── design-tokens.md              # 基础 Token、字阶、毛玻璃参数、WCAG 对比度与防 QQ 压糊规范
│   ├── sect-palettes.md              # 22 门派 + 纯阳双心法（24 套）完整色板与官方图标 URL 速查表
│   └── portrait-blend-spec.md        # 双层全景名片嵌合与人脸重心防裁算法说明
├── templates/
│   ├── liquid-glass-tokens.css       # 前端开箱即用 CSS Variables（24 套通透玻璃 + 刀宗双蓝底图 + 水印/徽印类）
│   ├── sect-icons.json               # 全 22 门派 + 全部心法官方公开图标 URL 与主题摘要映射表
│   ├── role-attribute-card.html      # 骨架 A：1604×1157 角色属性三栏大卡（支持 24 套切换 + 上传立绘 + Playwright 截图）
│   ├── role-card-demo.html           # 骨架 B：1440px 全景背景角色卡（支持 24 套切换 + 上传立绘 + Playwright 截图）
│   ├── dense-bento-card.html         # 骨架 C：1600px 高密双列平衡 Bento 防 QQ 压糊模板
│   └── sect_themes.py                # Python Pillow 独立零依赖模板（24 套色板 + 官方图标映射 + 双层名片嵌合）
└── scripts/
    └── verify_templates.py           # 独立自检脚本（校验 24 套对齐、WCAG ≥ 4.5:1 对比度、链接与双模渲染）
```

## 快速安装为 Agent Skill

直接克隆到对应 AI 工具的 Skills 目录即可自动识别：

```bash
# Antigravity / Codex（全局）
git clone https://github.com/Cys-cc/jx3-liquid-glass-ui.git ~/.agents/skills/jx3-liquid-glass-ui

# Cursor（全局）
git clone https://github.com/Cys-cc/jx3-liquid-glass-ui.git ~/.cursor/skills/jx3-liquid-glass-ui

# Claude Code（全局）
git clone https://github.com/Cys-cc/jx3-liquid-glass-ui.git ~/.claude/skills/jx3-liquid-glass-ui
```

也可克隆到单个项目根目录下的 `.agents/skills/`、`.cursor/skills/` 或 `.claude/skills/` 作为项目级 Skill。

安装后直接在对话里说例如：
> 「严格按 `jx3-liquid-glass-ui` 骨架 A，用 HTML/CSS 给我的剑三机器人重写角色属性卡（1604×1157），套用刀宗深色双蓝通透玻璃、440px 喷砂大水印与官方门派徽印，不要顶栏压头，12 件装备不要截断」

## 快速预览模板

- **骨架 A（角色属性三栏大卡）**：直接用浏览器打开 `templates/role-attribute-card.html`，支持实时切换全部 24 套门派/心法（自动联动官方图标 URL 与刀宗对角双蓝底图）及上传本地角色名片，Playwright 可直接截取 `#attrStage` 输出 `1604×1157` 成品卡。
- **骨架 B（全景名片角色卡）**：直接用浏览器打开 `templates/role-card-demo.html`，预览双层全景名片嵌合、42×42 玻璃托底徽印与喷砂水印效果，Playwright 直接截取 `#cardStage`。
- **骨架 C（高密双列 Bento）**：直接用浏览器打开 `templates/dense-bento-card.html`，预览 `1600px` 宽幅双列平衡防 QQ 压糊排版，Playwright 直接截取 `#bentoStage`。
- **Python Pillow 自检与出图**：
  ```bash
  pip install Pillow
  python3 -B scripts/verify_templates.py
  ```
  自动校验全部 24 套色板/图标对齐、WCAG ≥ 4.5:1 对比度，并在临时目录生成双模嵌合验证图。
