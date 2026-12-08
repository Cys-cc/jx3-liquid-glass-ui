# 22 门派 + 纯阳双心法色板与官方图标速查（24 套）

共包含 **10 套 Light 门派**、**12 套 Dark 门派** 与 **2 套纯阳双心法特化**（紫霞功、太虚剑意），全部 24 套已升级为 **iOS 27 V4 真通透液态玻璃**参数（Light/Dark 主面板 alpha 严格落在 `0.38–0.52`），且所有主文字、子卡文字与胶囊文字均通过 **WCAG ≥ 4.5:1** 自动化对比度校验。

> 机器可读资产请直接使用：
> - 前端 CSS Token 与组件类：[templates/liquid-glass-tokens.css](../templates/liquid-glass-tokens.css)
> - 22 门派 + 33 心法官方图标 JSON：[templates/sect-icons.json](../templates/sect-icons.json)
> - Python Pillow 独立引擎：[templates/sect_themes.py](../templates/sect_themes.py)

## Light 系（10 门派）

Clear 材质主面板 alpha `0.38`、Default `0.46`、Tinted `0.50–0.52`；子卡统一提亮至 `0.60–0.72`，配合 `backdrop-filter: blur(22px) saturate(1.4)` 折射底层渐变与 440px 门派大水印。

| 门派/心法 | 意境标签 | 模式 / 材质 | 背景渐变 | 主/辅强调色 | 主/次字色 | 主玻璃填充 (`--sect-panel-fill`) | 子卡填充 (`--sect-subpanel-fill`) | 胶囊文字 (`--sect-pill-text`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **七秀** | `七秀 · 云裳樱雪` | `light` / `tinted` | `#FEF4F7` → `#F7E2EA` | `#8B4460` / `#AD627E` | `#2B1B26` / `#543A4A` | `rgba(255, 252, 253, 0.5)` | `rgba(255, 255, 255, 0.7)` | `#783852` |
| **藏剑** | `藏剑 · 西湖鎏金` | `light` / `default` | `#FFF6CE` → `#F6D680` | `#854D0E` / `#B4690E` | `#2E1C00` / `#593A04` | `rgba(255, 253, 244, 0.46)` | `rgba(255, 255, 250, 0.66)` | `#693D04` |
| **纯阳** | `纯阳 · 太虚雪霁` | `light` / `clear` | `#E6F4FF` → `#C4E0F8` | `#075985` / `#0284C7` | `#0A2236` / `#204666` | `rgba(252, 254, 255, 0.38)` | `rgba(255, 255, 255, 0.6)` | `#064970` |
| **长歌** | `长歌 · 青竹松风` | `light` / `default` | `#E0F6F4` → `#B8E2E0` | `#0B5D66` / `#0E8A94` | `#09282E` / `#1B4B54` | `rgba(250, 255, 255, 0.46)` | `rgba(255, 255, 255, 0.66)` | `#084D56` |
| **蓬莱** | `蓬莱 · 烟海承霁` | `light` / `tinted` | `#D4DAE2` → `#ACB6C3` | `#325168` / `#4B6E88` | `#17212B` / `#324252` | `rgba(246, 249, 252, 0.52)` | `rgba(255, 255, 255, 0.72)` | `#254156` |
| **北天药宗** | `北天药宗 · 灵素青囊` | `light` / `tinted` | `#E4F8E8` → `#C0E8CA` | `#115E2D` / `#15803D` | `#0B2916` / `#1D4D2E` | `rgba(250, 255, 251, 0.5)` | `rgba(255, 255, 255, 0.7)` | `#0C5225` |
| **万灵山庄** | `万灵山庄 · 晨曦森境` | `light` / `default` | `#FEFCE0` → `#EEE598` | `#6E5F08` / `#8F7C10` | `#282406` / `#4E4712` | `rgba(255, 254, 244, 0.46)` | `rgba(255, 255, 250, 0.66)` | `#544904` |
| **段氏** | `段氏 · 云岚玉风` | `light` / `clear` | `#F9FBFD` → `#E4EAF2` | `#2E4F7E` / `#64748B` | `#162030` / `#3B4A62` | `rgba(255, 255, 255, 0.38)` | `rgba(255, 255, 255, 0.6)` | `#223F69` |
| **少林** | `少林 · 禅意檀金` | `light` / `default` | `#F6ECDE` → `#DECAB2` | `#7A4418` / `#9E642C` | `#2A1A0D` / `#523720` | `rgba(253, 249, 244, 0.46)` | `rgba(255, 253, 250, 0.66)` | `#5E3512` |
| **大侠** | `大侠 · 素简江湖` | `light` / `default` | `#F0F4FA` → `#D8E0EE` | `#1D4ED8` / `#475569` | `#181B22` / `#3D4452` | `rgba(253, 254, 255, 0.46)` | `rgba(255, 255, 255, 0.66)` | `#2A3447` |

## Dark 系（12 门派）

主面板使用 `0.44–0.52` 烟熏通透玻璃，子卡统一采用提亮半透玻璃（明度始终高于主面板），深色胶囊文字均选用高明度锐利浅色（WCAG 对比度 ≥ 8.9:1，杜绝暗底暗字）。

| 门派/心法 | 意境标签 | 模式 / 材质 | 背景渐变 | 主/辅强调色 | 主/次字色 | 主玻璃填充 (`--sect-panel-fill`) | 子卡填充 (`--sect-subpanel-fill`) | 胶囊文字 (`--sect-pill-text`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **明教** | `明教 · 日月圣火` | `dark` / `tinted` | `#52100A` → `#2A0908` | `#FFC49B` / `#FFB048` | `#FFF9F5` / `#FFE9DC` | `rgba(42, 10, 7, 0.48)` | `rgba(255, 238, 226, 0.12)` | `#FFEBE0` |
| **万花** | `万花 · 墨韵幽兰` | `dark` / `tinted` | `#0C0B16` → `#161126` | `#DBC7FF` / `#E2E8F0` | `#F8F6FF` / `#E5DDF9` | `rgba(14, 12, 26, 0.48)` | `rgba(246, 242, 255, 0.12)` | `#ECE5FF` |
| **唐门** | `唐门 · 玄靛千机` | `dark` / `tinted` | `#071430` → `#0C2656` | `#A6DCFF` / `#C6E7FF` | `#F4FAFF` / `#DCF0FF` | `rgba(9, 22, 50, 0.48)` | `rgba(230, 244, 255, 0.12)` | `#DCEEFF` |
| **苍云** | `苍云 · 玄铁赤盾` | `dark` / `default` | `#0E1116` → `#1C2028` | `#FDBA74` / `#E2E8F0` | `#F4F7FA` / `#DAE2EC` | `rgba(16, 20, 26, 0.44)` | `rgba(244, 248, 255, 0.12)` | `#EAF1FA` |
| **霸刀** | `霸刀 · 霜紫雷刀` | `dark` / `tinted` | `#0C0E22` → `#181C44` | `#C3CDFF` / `#93DCFD` | `#F4F7FF` / `#DCE4FC` | `rgba(14, 17, 38, 0.48)` | `rgba(238, 242, 255, 0.12)` | `#E4ECFF` |
| **凌雪阁** | `凌雪阁 · 隐龙绯刃` | `dark` / `default` | `#0A0C14` → `#120C18` | `#FFA1B2` / `#CBD5E1` | `#FFF5F7` / `#E8DCE4` | `rgba(14, 18, 28, 0.44)` | `rgba(255, 255, 255, 0.12)` | `#FFE4EC` |
| **衍天宗** | `衍天宗 · 星穹太玄` | `dark` / `tinted` | `#1A0C3A` → `#2E1460` | `#E8CEFF` / `#FDE047` | `#FAF7FF` / `#EFE6FF` | `rgba(24, 12, 54, 0.48)` | `rgba(244, 234, 255, 0.12)` | `#F5EBFF` |
| **刀宗** | `刀宗 · 此心问刃 · 断浪斩尘` | `dark` / `clear` | `#8ED0F6 → #3676B2 → #0A1E40` (135°) | `#9ED8FF` / `#E2F4FF` | `#FFFFFF` / `#EAF6FF` | `rgba(8, 26, 54, 0.52)` | `rgba(196, 228, 252, 0.08)` | `#EEF8FF` |
| **天策** | `天策 · 铁甲朱旗` | `dark` / `default` | `#111216` → `#1C181A` | `#FFA49C` / `#FCD34D` | `#FFF6F5` / `#F2DBD8` | `rgba(18, 19, 24, 0.44)` | `rgba(255, 246, 244, 0.12)` | `#FFD8D4` |
| **五毒** | `五毒 · 苗疆幽蛊` | `dark` / `tinted` | `#140A26` → `#20103A` | `#E6BCFF` / `#C4B5FD` | `#FAF5FF` / `#EFE8FD` | `rgba(22, 13, 42, 0.48)` | `rgba(242, 232, 255, 0.12)` | `#F0DEFF` |
| **丐帮** | `丐帮 · 烈酒琥珀` | `dark` / `default` | `#120C08` → `#26180C` | `#FCD34D` / `#FEF08A` | `#FFF9F2` / `#F2DFC8` | `rgba(20, 14, 10, 0.44)` | `rgba(255, 248, 238, 0.12)` | `#FFE5C4` |
| **无相楼** | `无相楼 · 绯金戏影` | `dark` / `tinted` | `#120812` → `#260E24` | `#FBB2E6` / `#FDE047` | `#FFF5FC` / `#F5DAF0` | `rgba(20, 10, 20, 0.48)` | `rgba(255, 242, 250, 0.12)` | `#FFE0F5` |

## 纯阳双心法特化（2 套）

角色查询链路应优先透传具体心法名（`kungfuName`），避免在中间层折叠回通用「纯阳」。

| 门派/心法 | 意境标签 | 模式 / 材质 | 背景渐变 | 主/辅强调色 | 主/次字色 | 主玻璃填充 (`--sect-panel-fill`) | 子卡填充 (`--sect-subpanel-fill`) | 胶囊文字 (`--sect-pill-text`) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **紫霞功** | `气纯 · 紫霞云岚` | `light` / `tinted` | `#ECE8FF` → `#D2DAFC` | `#4938CC` / `#0284C7` | `#16113A` / `#332B66` | `rgba(252, 251, 255, 0.5)` | `rgba(255, 255, 255, 0.7)` | `#35269E` |
| **太虚剑意** | `剑纯 · 太虚霜锋` | `light` / `clear` | `#F0F6FE` → `#D6E4F6` | `#1E56A0` / `#4A7EC7` | `#142642` / `#2D4870` | `rgba(249, 252, 255, 0.38)` | `rgba(255, 255, 255, 0.6)` | `#174582` |

## 特色色域拆解备忘

- **刀宗**：专属浅天蓝 × 深海蓝对角斜向渐变（`linear-gradient(135deg, #8ED0F6 0%, #3676B2 48%, #0A1E40 100%)`），Clear 烟熏深蓝玻璃（`rgba(8, 26, 54, 0.52)`）配冰蓝提亮子卡（`rgba(196, 228, 252, 0.08)`）与高对比冰白胶囊字（`#EEF8FF`）。
- **七秀**：淡樱粉雾（`#FEF4F7 → #F7E2EA`），Tinted 浅粉通透玻璃 + 绛梅红强调色，柔和清雅不发白板。
- **五毒**：纯暮紫幽蓝（无青绿底光干扰），深邃魅紫玻璃 + 银紫高亮边。
- **蓬莱**：莫兰迪淡雾灰蓝，克制雅致的海天雾感（主面板 alpha 由旧版 `0.821` 降回通透 `0.52`）。
- **衍天宗 / 唐门 / 万灵山庄**：强化主辅色区分，并在高亮按钮上通过 `contrast_text_for_rgb` 动态切换 `#111827` / `#FFFFFF`。

## 官方 Icon 三处固定落位规范

所有角色卡与属性大卡严禁裸贴无托底图标或省略门派视觉识别，必须将官方图标固定落在以下三处：

1. **顶栏水滴玻璃托底小徽印（`.jx3-icon-well`，`42×42`）**：内部包裹 `30×30` 官方门派大徽标，圆角 `12px`，浅色门派自动采用 `rgba(255,255,255,0.72)` 亮白水滴托底，深色门派采用 `rgba(255,255,255,0.14)` 晶透托底；在骨架 A 属性大卡中严格对齐中栏起点（`x = 523px`），绝不跨过左栏人物头顶。
2. **中栏/主面板正后方 440px 喷砂大水印 + 同心细光环（`.jx3-watermark-layer` / `.jx3-watermark-halo` / `.jx3-watermark-emblem`）**：置于背景与毛玻璃卡片之间（`z-index: 1`），由 520px/436px/352px 三重同心细光环与 440px 喷砂门派大徽标组成，支持 `<img>` 直出或 `.is-masked` CSS Mask 着色，透过上方 `blur(22px) saturate(1.4)` 玻璃面板隐约折射；属性大卡居中定位在 `(755px, 422px)`。
3. **角色档案心法徽章 / 无名片展台（`.jx3-icon-well--lg` `56×56` / `.jx3-icon-well--hero` `88×88`）与右栏底角余韵（`.jx3-watermark-corner`）**：角色头标优先显示具体心法 Icon（如气纯 `紫霞功`、剑纯 `太虚剑意`、奶秀 `云裳心经`），缺失名片立绘时于左栏居中渲染 `88×88` 大徽章展台；右栏装备卡底角保留低透明 `240px` 门派余韵暗纹。

## 22 门派官方图标 URL 速查

全部图标均来自剑三魔盒（JX3BOX）公开静态 CDN（`https://img.jx3box.com`）；注意 **无相楼** 位于 `/image/school/39.png`，其余 21 门派（含大侠）位于 `/image/force/<force_id>.png`。

| 门派 | Force ID | 模式 | 官方门派大徽标 URL | 下辖心法 |
| --- | --- | --- | --- | --- |
| **七秀** | `5` | `light` | `https://img.jx3box.com/image/force/5.png` | 冰心诀 / 云裳心经 |
| **藏剑** | `8` | `light` | `https://img.jx3box.com/image/force/8.png` | 问水诀 / 山居剑意 |
| **纯阳** | `4` | `light` | `https://img.jx3box.com/image/force/4.png` | 紫霞功 / 太虚剑意 |
| **万花** | `2` | `dark` | `https://img.jx3box.com/image/force/2.png` | 花间游 / 离经易道 |
| **天策** | `3` | `dark` | `https://img.jx3box.com/image/force/3.png` | 傲血战意 / 铁牢律 |
| **少林** | `1` | `light` | `https://img.jx3box.com/image/force/1.png` | 易筋经 / 洗髓经 |
| **明教** | `10` | `dark` | `https://img.jx3box.com/image/force/10.png` | 焚影圣诀 / 明尊琉璃体 |
| **唐门** | `7` | `dark` | `https://img.jx3box.com/image/force/7.png` | 惊羽诀 / 天罗诡道 |
| **五毒** | `6` | `dark` | `https://img.jx3box.com/image/force/6.png` | 毒经 / 补天诀 |
| **丐帮** | `9` | `dark` | `https://img.jx3box.com/image/force/9.png` | 笑尘诀 |
| **苍云** | `21` | `dark` | `https://img.jx3box.com/image/force/21.png` | 分山劲 / 铁骨衣 |
| **长歌** | `22` | `light` | `https://img.jx3box.com/image/force/22.png` | 莫问 / 相知 |
| **霸刀** | `23` | `dark` | `https://img.jx3box.com/image/force/23.png` | 北傲诀 |
| **蓬莱** | `24` | `light` | `https://img.jx3box.com/image/force/24.png` | 凌海诀 |
| **凌雪阁** | `25` | `dark` | `https://img.jx3box.com/image/force/25.png` | 隐龙诀 |
| **衍天宗** | `211` | `dark` | `https://img.jx3box.com/image/force/211.png` | 太玄经 |
| **北天药宗** | `212` | `light` | `https://img.jx3box.com/image/force/212.png` | 无方 / 灵素 |
| **刀宗** | `213` | `dark` | `https://img.jx3box.com/image/force/213.png` | 孤锋诀 |
| **万灵山庄** | `214` | `light` | `https://img.jx3box.com/image/force/214.png` | 山海心诀 |
| **段氏** | `215` | `light` | `https://img.jx3box.com/image/force/215.png` | 周天功 |
| **无相楼** | `39` | `dark` | `https://img.jx3box.com/image/school/39.png` | 幽罗引 |
| **大侠** | `0` | `light` | `https://img.jx3box.com/image/force/0.png` | — |

## 全 33 心法官方图标 URL 速查

Python 端可直接调用 `sect_themes.resolve_sect_icon_url(name)`（优先心法）或 `resolve_school_icon_url(name)`（强制门派）；前端可直接读取 `templates/sect-icons.json` 的 `kungfus` 与 `profiles` 字段。

| 心法 | 所属门派 | 专属主题变体 | 官方心法图标 URL |
| --- | --- | --- | --- |
| **紫霞功** | 纯阳 | 是（`data-sect="紫霞功"`） | `https://img.jx3box.com/image/xf/10014.png` |
| **太虚剑意** | 纯阳 | 是（`data-sect="太虚剑意"`） | `https://img.jx3box.com/image/xf/10015.png` |
| **易筋经** | 少林 | 沿用门派 | `https://img.jx3box.com/image/xf/10003.png` |
| **洗髓经** | 少林 | 沿用门派 | `https://img.jx3box.com/image/xf/10002.png` |
| **离经易道** | 万花 | 沿用门派 | `https://img.jx3box.com/image/xf/10028.png` |
| **花间游** | 万花 | 沿用门派 | `https://img.jx3box.com/image/xf/10021.png` |
| **傲血战意** | 天策 | 沿用门派 | `https://img.jx3box.com/image/xf/10026.png` |
| **铁牢律** | 天策 | 沿用门派 | `https://img.jx3box.com/image/xf/10062.png` |
| **冰心诀** | 七秀 | 沿用门派 | `https://img.jx3box.com/image/xf/10081.png` |
| **云裳心经** | 七秀 | 沿用门派 | `https://img.jx3box.com/image/xf/10080.png` |
| **问水诀** | 藏剑 | 沿用门派 | `https://img.jx3box.com/image/xf/10144.png` |
| **山居剑意** | 藏剑 | 沿用门派 | `https://img.jx3box.com/image/xf/10145.png` |
| **毒经** | 五毒 | 沿用门派 | `https://img.jx3box.com/image/xf/10175.png` |
| **补天诀** | 五毒 | 沿用门派 | `https://img.jx3box.com/image/xf/10176.png` |
| **惊羽诀** | 唐门 | 沿用门派 | `https://img.jx3box.com/image/xf/10224.png` |
| **天罗诡道** | 唐门 | 沿用门派 | `https://img.jx3box.com/image/xf/10225.png` |
| **焚影圣诀** | 明教 | 沿用门派 | `https://img.jx3box.com/image/xf/10242.png` |
| **明尊琉璃体** | 明教 | 沿用门派 | `https://img.jx3box.com/image/xf/10243.png` |
| **笑尘诀** | 丐帮 | 沿用门派 | `https://img.jx3box.com/image/xf/10268.png` |
| **分山劲** | 苍云 | 沿用门派 | `https://img.jx3box.com/image/xf/10390.png` |
| **铁骨衣** | 苍云 | 沿用门派 | `https://img.jx3box.com/image/xf/10389.png` |
| **莫问** | 长歌 | 沿用门派 | `https://img.jx3box.com/image/xf/10447.png` |
| **相知** | 长歌 | 沿用门派 | `https://img.jx3box.com/image/xf/10448.png` |
| **北傲诀** | 霸刀 | 沿用门派 | `https://img.jx3box.com/image/xf/10464.png` |
| **凌海诀** | 蓬莱 | 沿用门派 | `https://img.jx3box.com/image/xf/10533.png` |
| **隐龙诀** | 凌雪阁 | 沿用门派 | `https://img.jx3box.com/image/xf/10585.png` |
| **太玄经** | 衍天宗 | 沿用门派 | `https://img.jx3box.com/image/xf/10615.png` |
| **无方** | 北天药宗 | 沿用门派 | `https://img.jx3box.com/image/xf/10627.png` |
| **灵素** | 北天药宗 | 沿用门派 | `https://img.jx3box.com/image/xf/10626.png` |
| **孤锋诀** | 刀宗 | 沿用门派 | `https://img.jx3box.com/image/xf/10698.png` |
| **山海心诀** | 万灵山庄 | 沿用门派 | `https://img.jx3box.com/image/xf/10756.png` |
| **周天功** | 段氏 | 沿用门派 | `https://img.jx3box.com/image/xf/10786.png` |
| **幽罗引** | 无相楼 | 沿用门派 | `https://img.jx3box.com/image/xf/10821.png` |
