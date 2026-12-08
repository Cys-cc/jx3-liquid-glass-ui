# A / B / C 三套固定版式骨架与反例禁忌规范

严禁在任意旧卡片模板上“只换主题色、保留旧结构”。渲染任何《剑网3》卡片前，必须先按业务场景锁定以下三套骨架之一，再套用 [templates/liquid-glass-tokens.css](../templates/liquid-glass-tokens.css) 与 [templates/sect-icons.json](../templates/sect-icons.json)（或 Python 侧 [templates/sect_themes.py](../templates/sect_themes.py)）。

---

## 1. 骨架选择决策表

| 骨架 | 标准模板 | 基准画布 | 适用场景 | 标杆预览图 |
| --- | --- | --- | --- | --- |
| **骨架 A · 属性三栏大卡** | [templates/role-attribute-card.html](../templates/role-attribute-card.html) | `1604 × 1157px`（`H/W ≈ 0.72`） | 角色属性面板、装分、核心属性、12 件装备、奇穴快照 | [七秀浅色](../assets/previews/attr-light-qixiu.jpg) / [刀宗深色](../assets/previews/attr-dark-daozong.jpg) |
| **骨架 B · 全景名片角色卡** | [templates/role-card-demo.html](../templates/role-card-demo.html) | `1440px` 宽（中幅 `H/W 0.60–0.85`；长卡 `1200–1600px` 宽 `H/W ≤ 1.75`） | 角色档案、副本 CD、名剑战绩、资历诊断、秘境缺口、奇遇画卷、烟花记录 | [凌雪阁 CD](../assets/previews/raid-cd-dark-lingxue.jpg) / [七秀资历](../assets/previews/seniority-light-qixiu.jpg) |
| **骨架 C · 高密双列 Bento** | [templates/dense-bento-card.html](../templates/dense-bento-card.html) | `1600px` 宽（强约束 `H/W ≤ 2.20`） | 万宝楼单角色详情、全心法小药总表、20+ 项外观/清单/百科长表 | [高密双列 Bento](../assets/previews/dense-bento-2col.png) |

---

## 2. 骨架 A：角色属性三栏无顶条大卡（`1604 × 1157px`）

### 精确像素分栏与网格坐标

| 区域 | 水平范围 (`x`) | 垂直范围 (`y`) | 尺寸 | 对应 CSS 类 / 变量 | 硬性约束 |
| --- | --- | --- | --- | --- | --- |
| **左栏 · 纯开放立绘区** | `0 – 523px` | `0 – 960px`（顶到底） | 宽 `523px`（含 `44px` 渐隐外延） | `.jx3-portrait-column` / `.jx3-attr-portrait-slot` | 顶部直接贴 `y=0` 护发冠；右缘与底缘 C2 渐隐；**严禁出现顶部通栏或左下角归属卡片遮挡**；无名片时改为无硬框同心环门派展台 |
| **顶栏 · 轻身份与区服行** | `523 – 1566px` | `0 – 110px`（基线 `y=58px`） | 宽 `1043px` × 高 `110px` | `.jx3-attr-topbar`（`grid-column: 2 / 4`） | **仅跨中右两栏**；左侧放 `42×42` `.jx3-icon-well` + `.jx3-sect-pill` 意境/荣誉胶囊；右侧放 `电信区 · 区服 · 阵营` 轻量文字 |
| **中栏 · 属性主面板** | `523 – 987px` | `110 – 744px` | 宽 `464px` × 高 `634px` | `.jx3-attr-mid-col.jx3-glass-panel` | 含 `88×88` `.jx3-icon-well--hero` + 角色名/心法胶囊/帮会/ID + 装分主视区（左 `3px` `.jx3-accent-bar` + `60–62px` 粗体装分）+ 双主指标 + `2×2` `.jx3-glass-subpanel` 核心属性子卡 |
| **右栏 · 双列 12 装备展柜** | `1005 – 1566px` | `110 – 744px` | 宽 `561px` × 高 `634px` | `.jx3-attr-right-col.jx3-glass-panel` | 栏间距 `18px`，右侧留白 `38px`；内部 2 列 × 6 行（每行高 `92px`），每件含 `42×42` 品质槽 + 装备名 + 品级/精炼 + 大附魔/五彩石胶囊 + 附魔简写 + 五行石与来源；**严禁 `...` 省略号截断** |
| **底部行 1 · 其他属性** | `523 – 1566px` | `762 – 894px` | 宽 `1043px` × 高 `132px` | `.jx3-attr-bottom-span.jx3-glass-panel` | 单行 4–5 列自适应比例分配 + `1px` 竖分隔线，长标签与数字完整展示零截断 |
| **底部行 2 · 奇穴 6×2** | `523 – 1566px` | `912 – 1098px` | 宽 `1043px` × 高 `186px` | `.jx3-attr-bottom-span.jx3-glass-panel` | 6 列 × 2 行共 12 枚 `.jx3-glass-subpanel`（高 `48px`、间距 `12px`），每枚含 `01`–`12` 胶囊 + 奇穴名 |
| **背后大水印中心** | `x = 755px` | `y = 422px` | 光环 `520px` / 水印 `440px` | `.jx3-watermark-layer` + `.jx3-watermark-halo` + `.jx3-watermark-emblem` | 精准居中于中栏正后方，透过 `--sect-panel-fill`（alpha `0.38–0.52`）与 `blur(22px) saturate(1.4)` 隐约折射 |

---

## 3. 骨架 B：全景名片背景角色卡（`1440px`）

- **画布尺寸**：横/中幅卡 `1440px` 宽（`H/W ≈ 0.60–0.85`）；长卡（资历/奇遇/缺口）`1200–1600px` 宽（根节点加 `.is-tall`）。
- **三层景深结构**：
  1. `.jx3-portrait-ambient`（Layer 1）：原图 `1.18×` cover 铺底 + `blur(26px) saturate(1.16)` + `object-position: 34% 26%` 与门派光晕自然融合。
  2. `.jx3-portrait-hero`（Layer 2）：宽 `54%`、贴顶防裁发冠（`object-position: 50% 12%`），右缘 +（长卡时）底缘双平滑渐隐。
  3. `.jx3-watermark-layer`：右侧主信息区后方铺设 `500px` 同心细光环 + `420px` 喷砂门派大水印。
- **前景防遮脸网格**：
  - 顶部 `.jx3-hero-header-grid` 左侧锁定 `456px`（范围 `440–480px`）开放视窗给人物全脸与头冠；右侧 `.jx3-hero-right-stack` 放置标题玻璃卡（含 `56×56` `.jx3-icon-well--lg` + 角色名 + `.jx3-sect-pill`）与 `3` 列 KPI 玻璃砖。
  - 首块通栏主内容区自 `y >= 520px`（中幅可按人像下缘自 `y >= 410px`）展开，内部使用 `.jx3-bento-2col` 双列 `.jx3-glass-subpanel`。

---

## 4. 骨架 C：高密双列平衡 Bento 防 QQ 压糊模板（`1600px`）

- **画布宽度与纵横比**：固定 `1600px` 宽，强约束 `H/W <= 2.20`（严禁超过 `3.0` 触发 QQ 降采样糊字）。
- **四段纵深排布**：
  1. **主身份玻璃头卡**：左 `3px` `.jx3-accent-bar` + `56×56` `.jx3-icon-well--lg` + 编号/门派胶囊/状态胶囊 + 右侧价格或核心摘要 + 内部右下角 `240px` `.jx3-watermark-corner`。
  2. **4 列 KPI 玻璃条**：等宽 4 格，字号 `32px` 粗体数字 + 彩色状态圆点（`--jx3-orange` / `--jx3-purple` / `--jx3-blue`）。
  3. **紧凑档案条**：按字宽加权（如 `1.1fr 0.9fr 1fr 1.6fr 0.8fr`）横向收拢区服、门派、阵营、JJC、宠物等短字段，绝不浪费整行。
  4. **LPT 双列平衡 Bento 主体**：长文本列表按估算高度降序贪心分配到左右两列（`.jx3-bento-2col`），正文字号 `19–20px`、行距 `1.6×`，中文外观/技能名以词元为单位（`white-space: nowrap`）在顿号边界折行，绝不在词中间截断。
- **导出格式**：文件 `<= 2.8 MB` 时优先无损 **PNG**，超限时退回 JPEG `quality=95, subsampling=0`。

---

## 5. 官方门派 / 心法 Icon 三处固定落位

图标 URL 统一取自 [templates/sect-icons.json](../templates/sect-icons.json)（前端）或 `resolve_sect_icon_url` / `resolve_school_icon_url`（Python）：

| 落位 | 推荐尺寸与类名 | 视觉职责 | 图标选取优先级 |
| --- | --- | --- | --- |
| **1. 顶栏 / 标题玻璃托底徽印** | `42×42` `.jx3-icon-well`（顶栏）或 `56×56` `.jx3-icon-well--lg`（骨架 B/C 标题） | 半透水滴圆角玻璃托底（`--sect-icon-well-bg` + 1px 亮边），压住色彩并形成精致物化感 | 顶栏优先门派图标 `school_icon_url`；标题/身份区优先具体心法图标 `icon_url`（如气纯 `10014.png` / 剑纯 `10015.png`） |
| **2. 身份主徽 / 空状态展台** | `88×88` `.jx3-icon-well--hero` | 骨架 A 中栏角色名左侧 & 无名片时左栏同心环展台核心视觉锚点 | 优先 `icon_url`（具体心法），回退 `school_icon_url` |
| **3. 背后喷砂大水印 + 角落余韵** | 居中 `440px` `.jx3-watermark-emblem` + `520px` `.jx3-watermark-halo`；右栏/主卡右下角 `240px` `.jx3-watermark-corner` | 置于玻璃面板下层（`z-index: 1` 或 `.jx3-watermark-layer--inline`），透过真通透玻璃隐约折射门派气韵，**绝不抢正文对比度** | 统一使用门派图腾 `school_icon_url` |

---

## 6. 反例禁忌对照表（6 条一票否决红线）

| # | 反例禁忌（严禁出现） | 实测劣化后果 | 强制替代标准 |
| --- | --- | --- | --- |
| **1** | **顶部通栏横条压过人物头顶** | 切断成男高发冠与成女头饰，立绘沦为背景拼贴 | 骨架 A 顶栏严格限制在 `grid-column: 2 / 4`（`x=523..1566`）；骨架 B 左侧 `440–480px` 完全留空 |
| **2** | **立绘区左下角硬贴归属/状态浮窗** | 切碎角色衣襟与胸口构图，破坏无边框沉浸感 | 立绘展示区零浮窗、零角标、零相框；区服/阵营统一收至右上轻文案行 |
| **3** | **强套 16:9 扁屏硬塞导致 `...` 截断** | 12 件装备名、附魔、来源与属性大面积出现 `...` 不可读 | 角色属性卡必须采用骨架 A `1604×1157` 比例与 `561px` 双列装备宽；高密列表用骨架 C `1600px` 双列 Bento |
| **4** | **实心纯白板 / 实心不透明色块** | 彻底丢失 iOS 27 Liquid Glass 折射感，看不到背后光晕与门派水印 | 必须复用 `--sect-panel-fill`（Light `0.38–0.52` / Dark `0.44–0.52`）+ `backdrop-filter: blur(22px) saturate(1.4)` + 左上定向亮边 |
| **5** | **暗底暗字胶囊 / 硬编码白字亮钮** | 刀宗等深色门派胶囊文字发灰看不清，浅黄/浅青高亮底写白字刺眼糊成一片 | 全部 24 套必须复用经 WCAG ≥ 4.5:1 校验的 `--sect-pill-bg` / `--sect-pill-text`（或动态亮度切换 `#111827`/`#FFFFFF`） |
| **6** | **省略官方门派 Icon 或喷砂大水印** | 退化成普通灰白后台表格，失去剑三门派辨识度与光影层次 | 必须完整落地三处官方 Icon（`.jx3-icon-well` + `.jx3-watermark-halo` + `.jx3-watermark-emblem`），且不得在旧模板上只换颜色 |
