# JX3 Liquid Glass UI Skill

面向《剑网3》QQ 机器人与前端出图场景的 **iOS 27 Liquid Glass** 设计规范 Agent Skill，内置 **22 门派 + 纯阳双心法（共 24 套）色板**、**双层全景名片无边框嵌合算法** 与 **防 QQ 压糊的高密双列 Bento 模板**。同时支持 **前端（HTML/CSS + Playwright/Puppeteer）** 与 **Python Pillow** 双技术栈。

## 效果预览

> 以下均为使用脱敏虚构数据渲染的实际效果，展示 Light/Dark 双模门派色板、双层全景名片嵌合与高密防 QQ 压糊双列 Bento 排版。

| 深色门派 · 全高名片全景背景（凌雪阁副本 CD） | 浅色门派 · Clear 清透玻璃（剑纯角色档案） |
| :---: | :---: |
| ![凌雪阁副本CD预览](assets/previews/raid-cd-dark-lingxue.jpg) | ![剑纯角色档案预览](assets/previews/role-detail-light-jianchun.jpg) |

| 浅色门派 · 资历全景诊断（七秀淡樱粉） | 深色门派 · 秘境资历缺口（万花暮紫） |
| :---: | :---: |
| ![七秀资历诊断预览](assets/previews/seniority-light-qixiu.jpg) | ![万花秘境缺口预览](assets/previews/dungeon-gap-dark-wanhua.jpg) |

| 浅色门派 · 奇遇画卷多列图鉴（七秀） | 防 QQ 压糊 · 1600px 高密双列无损 PNG |
| :---: | :---: |
| ![七秀奇遇画卷预览](assets/previews/adventure-light-qixiu.jpg) | ![高密双列Bento预览](assets/previews/dense-bento-2col.png) |

## 目录结构

```text
jx3-liquid-glass-ui/
├── SKILL.md                          # Agent Skill 主入口（触发规则、设计红线、双栈流程与验收清单）
├── README.md                         # 本说明文档
├── assets/
│   └── previews/                     # 6 张 Light/Dark 与双列防压糊效果标杆图（脱敏虚构数据）
├── references/
│   ├── design-tokens.md              # 基础 Token、字阶、毛玻璃参数、WCAG 对比度与防 QQ 压糊规范
│   ├── sect-palettes.md              # 22 门派 + 纯阳双心法（24 套）完整色板速查表
│   └── portrait-blend-spec.md        # 双层全景名片嵌合与人脸重心防裁算法说明
├── templates/
│   ├── liquid-glass-tokens.css       # 前端开箱即用 CSS Variables（全部 24 套门派）+ 毛玻璃与渐隐遮罩类
│   ├── role-card-demo.html           # 前端单文件可交互预览页（直接浏览器打开或 Playwright 截图）
│   └── sect_themes.py                # Python Pillow 独立零依赖模板（24 套色板 + 双层全景名片嵌合）
└── scripts/
    └── verify_templates.py           # 独立自检脚本（校验 24 套色板、对比度并生成演示渲染图）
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
> 「按 `jx3-liquid-glass-ui` 规范，用前端 HTML/CSS 给我的剑三机器人写一张七秀资历诊断卡，带名片全景背景嵌合」

## 快速预览模板

- **前端预览**：直接用浏览器打开 `templates/role-card-demo.html`，右上角可实时切换全部 22 门派 + 纯阳双心法配色，并支持上传任意角色名片图预览双层全景嵌合效果。
- **Python Pillow 自检与出图**：
  ```bash
  pip install Pillow
  python3 scripts/verify_templates.py
  ```
  会在当前临时目录生成 `demo_hero_light.jpg`、`demo_hero_dark.jpg` 与 `demo_column_attr.jpg` 验证两套嵌合模式。
