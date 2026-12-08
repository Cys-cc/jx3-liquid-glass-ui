---
name: jx3-liquid-glass-ui
description: Design and render JX3 (剑网3) bot cards and web UI with iOS 27 V4 Liquid Glass aesthetics, 3 locked layout skeletons (A: 1604x1157 role attributes, B: 1440px panoramic portrait role cards, C: 1600px dense 2-col Bento), 22-sect + Chunyang dual-spec transparent palettes, official sect/kungfu icons, etched 440px watermarks, and anti-blur QQ export rules. Use whenever creating, rewriting, or styling JX3 bot cards in HTML/CSS/Playwright or Python Pillow.
---

# JX3 Liquid Glass UI Design System

面向《剑网3》QQ 机器人与前端出图（HTML/CSS + Playwright/Puppeteer 或 Python Pillow）的 **iOS 27 V4 Liquid Glass** 设计规范与可复用模板，锁定 **A / B / C 三套固定版式骨架**、**24 套真通透门派色板**、**22 门派 + 33 心法官方图标**、**440px 喷砂大水印** 与 **防 QQ 压糊双列 Bento 排版**。

> **第一铁律：禁止在旧模板上只换颜色！**
> 无论原项目已有何种旧卡片（尤其是 16:9 扁屏、带顶部通栏或左下角贴归属框的旧版属性卡），**严禁只替换颜色变量交差**。必须按业务场景选用下方 **骨架 A / B / C** 重排布局，再挂载通透玻璃 Token 与官方门派徽印。

## 一、先选固定骨架（强制路由）

| 骨架 | 模板文件 | 画布与比例 | 适用场景 |
| --- | --- | --- | --- |
| **骨架 A · 属性三栏大卡** | [templates/role-attribute-card.html](templates/role-attribute-card.html) | `1604 × 1157px`（`H/W ≈ 0.72`） | 角色属性、装分、核心属性、12 件装备、奇穴快照（左 `0–523px` 纯开放立绘，顶栏仅跨 `[523..1566]`） |
| **骨架 B · 全景名片角色卡** | [templates/role-card-demo.html](templates/role-card-demo.html) | `1440px` 宽（长卡 `1200–1600px` 加 `.is-tall`） | 角色档案、副本 CD、名剑战绩、资历诊断、秘境缺口、奇遇画卷、烟花记录 |
| **骨架 C · 高密双列 Bento** | [templates/dense-bento-card.html](templates/dense-bento-card.html) | `1600px` 宽（强制 `H/W <= 2.20`） | 万宝楼单角色详情、全心法小药总表、20+ 项外观/百科长表 |

完整像素分栏、网格坐标与三处官方 Icon 落位细则见 [references/layout-skeletons.md](references/layout-skeletons.md)。

## 二、何时启用门派主题 vs 中性主题

- **跟门派走（24 套门派/心法主题）**：绑定单角色或单一门派/心法的卡片（属性、资历、缺口、奇遇、战绩、烟花、单人副本 CD、角色档案、万宝楼单角色详情、单心法配装/小药/DPS）。
  - 优先传递具体心法名 `kungfuName`（`紫霞功` 气纯、`太虚剑意` 剑纯不折叠回通用 `纯阳`）。
  - 刀宗自动启用对角双蓝底图（`linear-gradient(135deg, #8ED0F6 0%, #3676B2 48%, #0A1E40 100%)`）；解析失败或为 `大侠` 时退回浅色中性主题。
- **中性或业务专属配色**：全服榜单、日常、开服状态、功能菜单、25 人开团、全心法小药总表、交易行、百战全景用浅色玻璃 Bento；金价/外观走势用深色对比卡。

## 三、六条一票否决反例红线

1. **禁止顶栏横条压过人物头顶**
   - 骨架 A 顶栏必须锁在 `.jx3-attr-topbar`（`grid-column: 2 / 4`，仅覆盖 `523–1566px`），左上 `0–523px` 完整留白给成男高发冠与成女头饰；骨架 B 左侧留足 `440–480px` 无遮挡头窗。
2. **禁止在立绘区左下角硬贴归属卡片或相框**
   - 严禁把名片切进矩形框，也严禁在人物胸口/衣襟左下角叠放区服/阵营/状态小卡。立绘必须用 `.jx3-portrait-column`（骨架 A）或 `.jx3-portrait-ambient` + `.jx3-portrait-hero`（骨架 B）平滑渐隐；区服与阵营统一放右上轻文案行。
3. **禁止 16:9 扁屏硬塞导致文字 `...` 截断**
   - 属性大卡严禁硬压进 16:9 宽扁框导致 12 件装备名/附魔/来源出现大量 `...`；必须按骨架 A `1604×1157`（中栏 `464px` + 右栏 `561px`）留足文字空间。密集长表严禁窄单列超长画布（`H/W > 3.0` 会触发 QQ 强降采样糊字），必须采用骨架 C `1600px` 双列平衡 Bento（`H/W <= 2.2`）与中文词元边界换行。
4. **禁止纯白实心板或实心贴纸卡片**
   - 必须保持真通透 Liquid Glass：Light 主面板 `--sect-panel-fill` alpha 控制在 `0.38–0.52`、Dark 烟熏玻璃 `0.44–0.52`，配合 `backdrop-filter: blur(22px) saturate(1.4)` 与左上定向亮边；子卡（`.jx3-glass-subpanel`）在浅色下更白亮（`0.60–0.72`）、在深色下轻提亮，绝不沉底塌陷。
5. **禁止暗底暗字胶囊与浅底硬写白字（WCAG ≥ 4.5:1）**
   - 严禁出现深蓝底配深蓝字胶囊或浅黄/浅青底强写 `#FFFFFF`；所有文字与胶囊必须复用已通过 WCAG ≥ 4.5:1 校验的 `--sect-text-*` / `--sect-pill-bg` / `--sect-pill-text`，动态强调色按钮按 sRGB 亮度在 `#111827` 与 `#FFFFFF` 间自动切换。
6. **禁止省略官方门派 Icon 与 440px 喷砂大水印**
   - 必须从 [templates/sect-icons.json](templates/sect-icons.json)（或 Python `resolve_sect_icon_url`）接入真实官方图标，落地三处固定锚点：顶栏/标题 `42×42` 或 `56×56` 玻璃托底徽印（`.jx3-icon-well`）、身份主徽 `88×88`（`.jx3-icon-well--hero`）、面板正后方 `520px` 同心细光环 + `440px` 喷砂大水印（`.jx3-watermark-halo` + `.jx3-watermark-emblem`）与右栏右下角 `240px` `.jx3-watermark-corner` 轻余韵。

## 四、双栈实施工作流

### A. 前端渲染栈（HTML/CSS + Vue/React + Playwright/Puppeteer）

1. 引入 [templates/liquid-glass-tokens.css](templates/liquid-glass-tokens.css) 并加载 [templates/sect-icons.json](templates/sect-icons.json)，在根容器挂载 `data-sect="<门派或心法名>"`。
2. 按场景直接基于对应骨架模板开发，不要另起炉灶：
   - 属性卡 → 复制 [templates/role-attribute-card.html](templates/role-attribute-card.html)（`.jx3-attr-stage` + `.jx3-attr-grid` + `.jx3-portrait-column`），Playwright 直接截取 `#attrStage` 输出 `1604×1157`。
   - 全景角色卡 → 复制 [templates/role-card-demo.html](templates/role-card-demo.html)（`.jx3-card-stage` + `.jx3-portrait-ambient` + `.jx3-portrait-hero` + `.jx3-hero-header-grid`），长卡加 `.is-tall`，截取 `#cardStage`。
   - 高密长表 → 复制 [templates/dense-bento-card.html](templates/dense-bento-card.html)（`1600px` + `.jx3-bento-2col` + 词元换行），截取 `#bentoStage`。
3. 导出规范：常规图文卡输出 **JPEG `quality=95`**；高密小字长卡在 `<= 2.8 MB` 时直接输出 **无损 PNG**（或 `deviceScaleFactor: 2`）。

### B. Python Pillow 渲染栈

1. 直接复用独立零依赖模块 [templates/sect_themes.py](templates/sect_themes.py)（仅依赖 `Pillow`）：
   ```python
   from sect_themes import (
       build_sect_backdrop,
       composite_role_portrait_blend,
       contrast_text_for_rgb,
       encode_image_to_base64,
       resolve_sect_icon_url,
       resolve_sect_ui_profile,
   )

   profile = resolve_sect_ui_profile("刀宗")  # 或 "七秀" / "紫霞功" / "太虚剑意"
   icon_url = resolve_sect_icon_url("刀宗")   # 官方门派/心法公开图标 URL
   canvas = build_sect_backdrop((1604, 1157), profile)
   composite_role_portrait_blend(
       canvas,
       profile,
       card_left=523,
       left_portrait=portrait_im,  # None 时安全降级
       mode="column",              # 骨架 B 角色卡传 mode="hero"
   )
   b64 = encode_image_to_base64(canvas, crisp_text=False)
   ```
2. 每次改动后务必运行离线自检脚本（带 `-B` 不生成 `.pyc`）：
   ```bash
   python3 -B scripts/verify_templates.py
   ```

## 五、交付前视觉验收清单

生成真实样图后，必须逐项对照标杆图目检以下 7 项：

- [ ] **已按场景选对骨架 A / B / C**，未在旧模板上只换颜色
- [ ] **无顶栏压头、无立绘浮窗**：左栏或左上立绘区完全开放，高发冠成男与成女零裁头、零遮脸
- [ ] **零 `...` 截断与零糊字**：12 件装备信息完整可读；密集长表 `H/W <= 2.2` 且手机 QQ 预览清晰
- [ ] **真实通透 Liquid Glass**：面板可隐约透出底层门派渐变、光晕与背后 `440px` 喷砂门派大水印，非实心白板
- [ ] **官方门派 Icon 三处落位完整**：`42×42`/`56×56` 玻璃托底徽印、身份主徽与背后喷砂大水印均清晰可辨
- [ ] **全 24 套 WCAG ≥ 4.5:1**：浅色（七秀/剑纯/藏剑）与深色（刀宗/万花/凌雪阁）胶囊、标题、正文无暗底暗字或浅底白字
- [ ] **兜底态健壮**：无名片、空数据、超长角色名/帮会名均不报错、不重叠、不破版

## 六、深入参考文档（按需查阅）

- A / B / C 三套骨架像素分栏、三处官方 Icon 落位与反例禁忌表：[references/layout-skeletons.md](references/layout-skeletons.md)
- 基础 Token、字阶、毛玻璃光学参数与防 QQ 压糊细则：[references/design-tokens.md](references/design-tokens.md)
- 全 22 门派 + 纯阳双心法（24 套）色板与官方图标 URL 速查：[references/sect-palettes.md](references/sect-palettes.md)
- 双层全景名片嵌合算法与人脸重心防裁细则：[references/portrait-blend-spec.md](references/portrait-blend-spec.md)
