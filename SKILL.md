---
name: jx3-liquid-glass-ui
description: Design and render JX3 (剑网3) bot cards and web UI with iOS 27 Liquid Glass aesthetics, 22-sect + Chunyang dual-spec palettes, two-layer atmospheric show-card portrait blending, and anti-blur dense Bento layouts for QQ. Use when creating, styling, or optimizing JX3 bot images (HTML/CSS/Playwright or Python Pillow), role cards, seniority diagnostics, raid CDs, arena stats, or Wanbaolou detail sheets.
---

# JX3 Liquid Glass UI Design System

一套面向《剑网3》QQ 机器人与前端渲染（HTML/CSS + Playwright/Puppeteer 或 Python Pillow）的 **iOS 27 Liquid Glass** 视觉规范与可复用模板，涵盖 **22 门派 + 纯阳双心法（24 套）色板**、**双层全景名片嵌合算法** 与 **防 QQ 压缩糊字的高密双列 Bento 排版**。

## 何时启用门派主题 vs 中性主题

- **跟门派走（24 套门派/心法主题）**：明确绑定单个角色或单一门派/心法的卡片（角色属性、资历诊断/缺口/作业单、奇遇画卷、未做奇遇、名剑战绩、烟花记录、单角色副本 CD、角色档案、万宝楼单角色详情、单心法攻略/配装/小药/DPS）。
  - 优先传递具体心法名 `kungfuName`（例如 `紫霞功` / `太虚剑意` 不折叠回通用 `纯阳`）。
  - 解析失败或为 `大侠` 时退回浅色中性主题。
- **保持中性或业务专属配色**：全服/全局榜单、日常、开服状态、功能菜单、25 人开团、全心法小药总表、交易行、百战全景（浅色玻璃 Bento）；金价走势与外观走势（深色/炭灰对比卡）。

## 视觉硬性红线

1. **防 QQ 压糊（最关键）**
   - 密集长表（如万宝楼角色详情、20+ 项列表）禁止使用窄单列超长画布（`H/W > 3.0` 会触发 QQ 客户端强降采样糊字）。
   - 采用 **1440–1600px 宽幅 + 智能双列平衡 Bento 瀑布流**，将纵横比压至 `H/W <= 2.2`。
   - 正文字号不低于 `18–20px`（行距 `1.55–1.65×`），中文按词元边界换行，不在外观/技能名中间硬截断。
   - 图片导出：常规图用 **JPEG `quality=95, subsampling=0`**；高密小字长卡在 `<= 2.8 MB` 时优先 **无损 PNG**（Playwright 截图使用 `deviceScaleFactor: 2` 或直接 1600px 原生宽 + PNG）。
2. **双层全景名片嵌合（零硬边、零遮脸）**
   - 严禁把玩家名片硬切进生硬矩形相框里。
   - **角色属性卡（`mode="column"`）**：左侧整栏无边框立绘（右缘 + 底缘平滑渐隐）+ 右侧中/右玻璃属性与装备列。
   - **其他个人角色卡（`mode="hero"`）**：
     - **Layer 1（全景景深氛围底）**：名片 `1.18×` cover 铺底 + 景深虚化 + 明暗自适应门派色融合（Light 暗部提亮不发灰，Dark 高光轻压保白字对比）。
     - **Layer 2（放大清晰主体）**：横/中幅卡（`H <= 1100`）人物纵贯 **85%–100% 画布高**、宽延展至 `48%–60%`；长卡（`H > 1100`）放大至 **`800–1080px` 高**，右缘 + 底缘双向 C2 smootherstep 渐隐至 `alpha=0`。
   - 左侧头区留出 `440–480px` 无遮挡展示窗，首块通栏正文自 `y >= 520–570px` 起，确保高发冠成男与成女全脸、眼鼻嘴、下巴零遮挡、零裁头；无名片时自动优雅降级。
3. **Liquid Glass 层次与 WCAG ≥ 4.5:1 对比度**
   - 主面板半透折射背景光晕 + 左上定向亮边（1px highlight rim）+ 双层弥散阴影；子卡在浅色下更白亮、在深色下明度高于主面板（杜绝实心贴纸与层次塌陷）。
   - 浅色卡片的表格与小字用深色（`#1C1C1E` / `#3A3A3C`）；深色卡片正文与坐标轴用浅色。
   - 所有高亮强调色徽标/按钮禁止硬编码 `#FFFFFF` 字色，必须按背景 sRGB 相对亮度在 `#111827` 与 `#FFFFFF` 之间动态切换。
   - 状态（已通关/进行中/短板/领先）必须同时用**文字或进度点 + 颜色**双通道表达。

## 双栈实施工作流

### A. 前端渲染栈（HTML/CSS + Vue/React + Playwright/Puppeteer）

1. 引入 [templates/liquid-glass-tokens.css](templates/liquid-glass-tokens.css)，在根节点挂载 `data-sect="<门派或心法名>"`（长卡额外加 `is-tall`）。
2. 参考 [templates/role-card-demo.html](templates/role-card-demo.html) 组织三层结构：
   - `.jx3-portrait-ambient`（Layer 1 虚化氛围底）
   - `.jx3-portrait-hero`（Layer 2 右/底遮罩渐隐清晰主体）
   - `.jx3-card-content`（`.jx3-hero-header-grid` + `.jx3-glass-panel` + `.jx3-bento-2col`）
3. 无头浏览器截图时设置固定视口宽（如 `1440px` 或 `1600px`），高密文字卡直接输出 `PNG`，常规图文卡用高质量 `JPEG (quality: 95)`。

### B. Python Pillow 渲染栈

1. 直接复用独立模板 [templates/sect_themes.py](templates/sect_themes.py)（零外部业务依赖，仅依赖 `Pillow`）：
   ```python
   from sect_themes import (
       build_sect_backdrop,
       composite_role_portrait_blend,
       contrast_text_for_rgb,
       encode_image_to_base64,
       resolve_sect_ui_profile,
   )

   profile = resolve_sect_ui_profile("七秀")  # 或 "紫霞功" / "万花" / "刀宗"
   canvas = build_sect_backdrop((1440, 960), profile)
   composite_role_portrait_blend(
       canvas,
       profile,
       card_left=468,
       left_portrait=portrait_im,  # None 时安全降级
       mode="hero",                # 属性卡传 mode="column"
   )
   # 先嵌合人物背景，再在 canvas 上绘制磨砂玻璃面板与正文，最后高清编码：
   b64 = encode_image_to_base64(canvas, crisp_text=False)
   ```
2. 每次改动渲染后执行验证脚本确认色板与双模嵌合正常：
   ```bash
   python3 scripts/verify_templates.py
   ```

## 出图视觉验收清单

交付任何卡片前，必须生成真实样图并目检以下 6 项：

- [ ] 纵横比合理（密集长表 `H/W <= 2.2`），缩小到手机 QQ 预览尺寸仍字迹清晰
- [ ] 名片立绘右缘与底缘平滑融入背景，无任何硬切线或矩形边框
- [ ] 高发冠成男与成女测试样例均不裁头、不遮眼鼻嘴与下巴
- [ ] 浅色（如七秀/剑纯/藏剑）与深色（如万花/刀宗/凌雪阁）玻璃面板文字对比度 ≥ 4.5:1
- [ ] 无名片、空数据、超长角色名/帮会名均不报错、不重叠、不截断错位
- [ ] 状态色块与高亮按钮上的文字清晰可读（未在浅黄/浅青底上强写白字）

## 深入参考文档（按需查阅）

- 基础 Token、字阶、毛玻璃参数与防 QQ 压糊细则：[references/design-tokens.md](references/design-tokens.md)
- 全 22 门派 + 纯阳双心法（24 套）完整色板表：[references/sect-palettes.md](references/sect-palettes.md)
- 双层全景名片嵌合算法与人脸重心构图细则：[references/portrait-blend-spec.md](references/portrait-blend-spec.md)
