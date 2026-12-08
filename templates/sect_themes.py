"""JX3 Liquid Glass UI — 独立可复用 22 门派色板 + 双层全景名片嵌合模板（纯 Pillow，零外部业务依赖）。

依赖：仅需 `Pillow`（`pip install Pillow`）。

核心导出：
- `SECT_UI_PROFILES`（22 门派）与 `KUNGFU_UI_PROFILES`（紫霞功 / 太虚剑意）
- `SCHOOL_ICON_URL_MAP`（22 门派官方图标 URL）与 `KUNGFU_ICON_URL_MAP`（33 心法官方图标 URL）
- `resolve_sect_ui_profile(name)`：按门派/心法/别名解析主题配置
- `resolve_sect_icon_url(name)` / `resolve_school_icon_url(name)`：按门派/心法/别名解析官方图标 URL
- `contrast_text_for_rgb(rgb)`：按 WCAG 相对亮度动态返回 `#111827` 或 `#FFFFFF`
- `build_sect_backdrop(size, profile)`：生成门派渐变 + 意境光晕底图（含刀宗双蓝特化）
- `composite_role_portrait_blend(canvas, profile, ...)`：
  - `mode="hero"`：Layer 1 人物全景景深氛围背景 + Layer 2 放大清晰人物主体（右/底 C2 smootherstep 零硬边渐隐 + 人脸重心与发冠保护）
  - `mode="column"`：左侧整栏无边框名片嵌合（适合角色属性双栏/三栏大卡）
- `encode_image_to_base64(image, ...)`：防 QQ 糊字的高清编码（默认 JPEG q=95 subsampling=0，`crisp_text=True` 优先无损 PNG）
"""
from __future__ import annotations

import base64
import re
from io import BytesIO
from math import exp
from typing import Any

from PIL import Image, ImageChops, ImageEnhance, ImageFilter

SECT_UI_PROFILES: dict[str, dict[str, Any]] = {'七秀': {'school': '七秀',
        'short': '秀',
        'tagline': '云裳樱雪',
        'mode': 'light',
        'material': 'tinted',
        'motif': 'silk',
        'bg_top': (254, 244, 247),
        'bg_bottom': (247, 226, 234),
        'glows': ((0.18, 0.16, 0.54, (255, 255, 255), 205),
                  (0.82, 0.22, 0.5, (242, 192, 208), 108),
                  (0.46, 0.78, 0.56, (255, 248, 250), 178),
                  (0.84, 0.84, 0.42, (232, 174, 194), 76)),
        'ribbons': ((234, 178, 196), (251, 234, 240), (255, 252, 253)),
        'panel_fill': (255, 252, 253, 74),
        'subpanel_fill': (255, 255, 255, 102),
        'tint_overlay': (234, 178, 196, 10),
        'border': (255, 250, 252, 184),
        'highlight_rim': (255, 255, 255, 248),
        'accent': '#8B4460',
        'accent_soft': '#FAF0F4',
        'accent_secondary': '#AD627E',
        'text_primary': '#2B1B26',
        'text_secondary': '#543A4A',
        'text_muted': '#6E5062',
        'pill_bg': '#F8E7EE',
        'pill_text': '#783852',
        'bar_bg': '#EED6E0',
        'holo_edge': (196, 134, 156, 205),
        'holo_sweep': (255, 240, 246),
        'holo_rim': (246, 206, 220, 205),
        'label': '七秀',
        'icon_name': '七秀',
        'variant': ''},
 '藏剑': {'school': '藏剑',
        'short': '藏',
        'tagline': '西湖鎏金',
        'mode': 'light',
        'material': 'default',
        'motif': 'blade',
        'bg_top': (255, 246, 206),
        'bg_bottom': (246, 214, 128),
        'glows': ((0.18, 0.16, 0.52, (255, 254, 240), 192),
                  (0.82, 0.22, 0.52, (245, 188, 36), 122),
                  (0.48, 0.78, 0.54, (255, 248, 216), 170),
                  (0.84, 0.84, 0.42, (217, 148, 12), 82)),
        'ribbons': ((234, 179, 8), (255, 236, 158), (255, 254, 242)),
        'panel_fill': (255, 253, 244, 72),
        'subpanel_fill': (255, 255, 250, 98),
        'tint_overlay': (234, 179, 8, 12),
        'border': (255, 252, 234, 170),
        'highlight_rim': (255, 255, 246, 245),
        'accent': '#854D0E',
        'accent_soft': '#FEF3C7',
        'accent_secondary': '#B4690E',
        'text_primary': '#2E1C00',
        'text_secondary': '#593A04',
        'text_muted': '#6B490A',
        'pill_bg': '#FCE8A6',
        'pill_text': '#693D04',
        'bar_bg': '#EBD07C',
        'holo_edge': (180, 122, 10, 220),
        'holo_sweep': (255, 244, 172),
        'holo_rim': (255, 218, 72, 215),
        'label': '藏剑',
        'icon_name': '藏剑',
        'variant': ''},
 '纯阳': {'school': '纯阳',
        'short': '纯',
        'tagline': '太虚雪霁',
        'mode': 'light',
        'material': 'clear',
        'motif': 'orbit',
        'bg_top': (230, 244, 255),
        'bg_bottom': (196, 224, 248),
        'glows': ((0.18, 0.16, 0.54, (255, 255, 255), 208),
                  (0.8, 0.22, 0.52, (125, 198, 252), 132),
                  (0.46, 0.78, 0.54, (242, 250, 255), 175),
                  (0.84, 0.84, 0.44, (86, 174, 242), 86)),
        'ribbons': ((112, 190, 248), (224, 244, 255), (255, 255, 255)),
        'panel_fill': (252, 254, 255, 56),
        'subpanel_fill': (255, 255, 255, 86),
        'tint_overlay': (78, 168, 232, 10),
        'border': (255, 255, 255, 180),
        'highlight_rim': (255, 255, 255, 248),
        'accent': '#075985',
        'accent_soft': '#E1F2FC',
        'accent_secondary': '#0284C7',
        'text_primary': '#0A2236',
        'text_secondary': '#204666',
        'text_muted': '#2E587A',
        'pill_bg': '#D9EEFA',
        'pill_text': '#064970',
        'bar_bg': '#BFDDF2',
        'holo_edge': (34, 108, 158, 210),
        'holo_sweep': (224, 246, 255),
        'holo_rim': (178, 228, 255, 215),
        'label': '纯阳',
        'icon_name': '纯阳',
        'variant': ''},
 '长歌': {'school': '长歌',
        'short': '歌',
        'tagline': '青竹松风',
        'mode': 'light',
        'material': 'default',
        'motif': 'wave',
        'bg_top': (224, 246, 244),
        'bg_bottom': (184, 226, 224),
        'glows': ((0.18, 0.16, 0.52, (252, 255, 255), 196),
                  (0.82, 0.24, 0.5, (78, 196, 198), 116),
                  (0.46, 0.78, 0.54, (238, 252, 252), 165),
                  (0.84, 0.84, 0.42, (46, 168, 174), 78)),
        'ribbons': ((72, 192, 196), (214, 246, 246), (252, 255, 255)),
        'panel_fill': (250, 255, 255, 70),
        'subpanel_fill': (255, 255, 255, 96),
        'tint_overlay': (22, 148, 162, 12),
        'border': (255, 255, 255, 168),
        'highlight_rim': (255, 255, 255, 242),
        'accent': '#0B5D66',
        'accent_soft': '#DCF3F5',
        'accent_secondary': '#0E8A94',
        'text_primary': '#09282E',
        'text_secondary': '#1B4B54',
        'text_muted': '#285C66',
        'pill_bg': '#D2EEF2',
        'pill_text': '#084D56',
        'bar_bg': '#B4DCE0',
        'holo_edge': (24, 114, 124, 215),
        'holo_sweep': (214, 250, 254),
        'holo_rim': (138, 226, 234, 200),
        'label': '长歌',
        'icon_name': '长歌',
        'variant': ''},
 '蓬莱': {'school': '蓬莱',
        'short': '蓬',
        'tagline': '烟海承霁',
        'mode': 'light',
        'material': 'tinted',
        'motif': 'wave',
        'bg_top': (212, 218, 226),
        'bg_bottom': (172, 182, 195),
        'glows': ((0.18, 0.16, 0.54, (246, 248, 252), 196),
                  (0.82, 0.22, 0.5, (118, 142, 164), 124),
                  (0.46, 0.78, 0.54, (214, 221, 230), 156),
                  (0.84, 0.84, 0.44, (84, 110, 132), 92)),
        'ribbons': ((120, 144, 166), (206, 216, 226), (252, 254, 255)),
        'panel_fill': (246, 249, 252, 138),
        'subpanel_fill': (255, 255, 255, 162),
        'tint_overlay': (78, 102, 124, 12),
        'border': (255, 255, 255, 192),
        'highlight_rim': (255, 255, 255, 248),
        'accent': '#325168',
        'accent_soft': '#E1E7EE',
        'accent_secondary': '#4B6E88',
        'text_primary': '#17212B',
        'text_secondary': '#324252',
        'text_muted': '#46586B',
        'pill_bg': '#D8E0E9',
        'pill_text': '#254156',
        'bar_bg': '#BAC6D4',
        'holo_edge': (68, 92, 112, 218),
        'holo_sweep': (232, 238, 245),
        'holo_rim': (172, 188, 204, 215),
        'label': '蓬莱',
        'icon_name': '蓬莱',
        'variant': ''},
 '北天药宗': {'school': '北天药宗',
          'short': '药',
          'tagline': '灵素青囊',
          'mode': 'light',
          'material': 'tinted',
          'motif': 'silk',
          'bg_top': (228, 248, 232),
          'bg_bottom': (192, 232, 202),
          'glows': ((0.18, 0.16, 0.52, (250, 255, 250), 192),
                    (0.82, 0.22, 0.5, (74, 206, 118), 118),
                    (0.46, 0.78, 0.54, (238, 252, 240), 165),
                    (0.84, 0.84, 0.42, (34, 172, 86), 82)),
          'ribbons': ((84, 198, 122), (218, 248, 224), (252, 255, 252)),
          'panel_fill': (250, 255, 251, 64),
          'subpanel_fill': (255, 255, 255, 92),
          'tint_overlay': (34, 158, 78, 14),
          'border': (250, 255, 251, 168),
          'highlight_rim': (255, 255, 255, 244),
          'accent': '#115E2D',
          'accent_soft': '#DCF4E4',
          'accent_secondary': '#15803D',
          'text_primary': '#0B2916',
          'text_secondary': '#1D4D2E',
          'text_muted': '#295E3C',
          'pill_bg': '#D5F0DD',
          'pill_text': '#0C5225',
          'bar_bg': '#B8DFC4',
          'holo_edge': (30, 118, 60, 215),
          'holo_sweep': (222, 255, 230),
          'holo_rim': (142, 228, 166, 200),
          'label': '北天药宗',
          'icon_name': '北天药宗',
          'variant': ''},
 '万灵山庄': {'school': '万灵山庄',
          'short': '灵',
          'tagline': '晨曦森境',
          'mode': 'light',
          'material': 'default',
          'motif': 'ink',
          'bg_top': (254, 252, 224),
          'bg_bottom': (238, 229, 152),
          'glows': ((0.18, 0.16, 0.54, (255, 254, 238), 196),
                    (0.82, 0.22, 0.52, (238, 222, 102), 132),
                    (0.46, 0.78, 0.54, (252, 249, 212), 172),
                    (0.84, 0.84, 0.42, (206, 192, 68), 84)),
          'ribbons': ((218, 202, 86), (248, 242, 182), (255, 254, 242)),
          'panel_fill': (255, 254, 244, 72),
          'subpanel_fill': (255, 255, 250, 100),
          'tint_overlay': (204, 188, 62, 12),
          'border': (255, 254, 240, 174),
          'highlight_rim': (255, 255, 248, 246),
          'accent': '#6E5F08',
          'accent_soft': '#F6F2D4',
          'accent_secondary': '#8F7C10',
          'text_primary': '#282406',
          'text_secondary': '#4E4712',
          'text_muted': '#5F571C',
          'pill_bg': '#EFE9B8',
          'pill_text': '#544904',
          'bar_bg': '#DDD596',
          'holo_edge': (148, 134, 34, 215),
          'holo_sweep': (252, 248, 202),
          'holo_rim': (232, 218, 114, 205),
          'label': '万灵山庄',
          'icon_name': '万灵山庄',
          'variant': ''},
 '段氏': {'school': '段氏',
        'short': '段',
        'tagline': '云岚玉风',
        'mode': 'light',
        'material': 'clear',
        'motif': 'ink',
        'bg_top': (249, 251, 253),
        'bg_bottom': (228, 234, 242),
        'glows': ((0.18, 0.16, 0.58, (255, 255, 255), 230),
                  (0.82, 0.24, 0.48, (206, 218, 234), 110),
                  (0.5, 0.78, 0.56, (255, 255, 255), 200),
                  (0.86, 0.84, 0.36, (186, 200, 220), 78)),
        'ribbons': ((176, 192, 214), (218, 226, 238), (255, 255, 255)),
        'panel_fill': (255, 255, 255, 56),
        'subpanel_fill': (255, 255, 255, 92),
        'tint_overlay': (148, 168, 196, 8),
        'border': (255, 255, 255, 195),
        'highlight_rim': (255, 255, 255, 250),
        'accent': '#2E4F7E',
        'accent_soft': '#EBF0F7',
        'accent_secondary': '#64748B',
        'text_primary': '#162030',
        'text_secondary': '#3B4A62',
        'text_muted': '#4E5E76',
        'pill_bg': '#E4EBF4',
        'pill_text': '#223F69',
        'bar_bg': '#D0DAE8',
        'holo_edge': (74, 104, 148, 205),
        'holo_sweep': (246, 250, 255),
        'holo_rim': (200, 216, 238, 215),
        'label': '段氏',
        'icon_name': '段氏',
        'variant': ''},
 '少林': {'school': '少林',
        'short': '少',
        'tagline': '禅意檀金',
        'mode': 'light',
        'material': 'default',
        'motif': 'zen',
        'bg_top': (246, 236, 222),
        'bg_bottom': (222, 202, 178),
        'glows': ((0.18, 0.16, 0.52, (254, 249, 240), 188),
                  (0.8, 0.22, 0.5, (214, 174, 122), 124),
                  (0.46, 0.78, 0.54, (248, 240, 228), 160),
                  (0.84, 0.84, 0.42, (186, 136, 82), 82)),
        'ribbons': ((196, 158, 112), (242, 228, 208), (255, 250, 242)),
        'panel_fill': (253, 249, 244, 74),
        'subpanel_fill': (255, 253, 250, 102),
        'tint_overlay': (146, 108, 72, 12),
        'border': (255, 250, 242, 166),
        'highlight_rim': (255, 252, 248, 242),
        'accent': '#7A4418',
        'accent_soft': '#EFE5D8',
        'accent_secondary': '#9E642C',
        'text_primary': '#2A1A0D',
        'text_secondary': '#523720',
        'text_muted': '#61442B',
        'pill_bg': '#EADBC8',
        'pill_text': '#5E3512',
        'bar_bg': '#D6BFA6',
        'holo_edge': (118, 82, 46, 215),
        'holo_sweep': (242, 228, 210),
        'holo_rim': (212, 186, 158, 200),
        'label': '少林',
        'icon_name': '少林',
        'variant': ''},
 '大侠': {'school': '大侠',
        'short': '侠',
        'tagline': '素简江湖',
        'mode': 'light',
        'material': 'default',
        'motif': 'silk',
        'bg_top': (240, 244, 250),
        'bg_bottom': (216, 224, 238),
        'glows': ((0.18, 0.16, 0.54, (255, 255, 255), 200),
                  (0.8, 0.22, 0.5, (186, 202, 228), 118),
                  (0.46, 0.78, 0.54, (246, 249, 254), 165)),
        'ribbons': ((176, 192, 218), (236, 241, 248), (255, 255, 255)),
        'panel_fill': (253, 254, 255, 74),
        'subpanel_fill': (255, 255, 255, 102),
        'tint_overlay': (108, 122, 148, 10),
        'border': (255, 255, 255, 172),
        'highlight_rim': (255, 255, 255, 244),
        'accent': '#1D4ED8',
        'accent_soft': '#E6F0FF',
        'accent_secondary': '#475569',
        'text_primary': '#181B22',
        'text_secondary': '#3D4452',
        'text_muted': '#4F5766',
        'pill_bg': '#E4EAF4',
        'pill_text': '#2A3447',
        'bar_bg': '#CBD3E0',
        'holo_edge': (76, 86, 104, 210),
        'holo_sweep': (244, 248, 255),
        'holo_rim': (224, 232, 244, 205),
        'label': '大侠',
        'icon_name': '大侠',
        'variant': ''},
 '明教': {'school': '明教',
        'short': '明',
        'tagline': '日月圣火',
        'mode': 'dark',
        'material': 'tinted',
        'motif': 'ember',
        'bg_top': (82, 16, 10),
        'bg_bottom': (42, 9, 8),
        'glows': ((0.18, 0.16, 0.54, (236, 59, 24), 115),
                  (0.84, 0.22, 0.5, (252, 123, 3), 95),
                  (0.5, 0.8, 0.52, (242, 88, 33), 98)),
        'ribbons': ((242, 88, 33), (252, 123, 3), (255, 212, 182)),
        'panel_fill': (42, 10, 7, 154),
        'subpanel_fill': (255, 238, 226, 20),
        'tint_overlay': (242, 88, 33, 16),
        'border': (255, 182, 140, 112),
        'highlight_rim': (255, 224, 198, 208),
        'accent': '#FFC49B',
        'accent_soft': '#6B1D12',
        'accent_secondary': '#FFB048',
        'text_primary': '#FFF9F5',
        'text_secondary': '#FFE9DC',
        'text_muted': '#FCE0D0',
        'pill_bg': '#7A2012',
        'pill_text': '#FFEBE0',
        'bar_bg': '#5E1E14',
        'holo_edge': (236, 59, 24, 232),
        'holo_sweep': (255, 218, 190),
        'holo_rim': (252, 123, 3, 222),
        'label': '明教',
        'icon_name': '明教',
        'variant': ''},
 '万花': {'school': '万花',
        'short': '花',
        'tagline': '墨韵幽兰',
        'mode': 'dark',
        'material': 'tinted',
        'motif': 'ink',
        'bg_top': (12, 11, 22),
        'bg_bottom': (22, 17, 38),
        'glows': ((0.76, 0.22, 0.52, (124, 82, 196), 94),
                  (0.2, 0.76, 0.48, (76, 56, 128), 86),
                  (0.52, 0.46, 0.36, (152, 126, 212), 54)),
        'ribbons': ((138, 104, 208), (192, 180, 236), (238, 234, 255)),
        'panel_fill': (14, 12, 26, 90),
        'subpanel_fill': (246, 242, 255, 22),
        'tint_overlay': (124, 88, 198, 14),
        'border': (210, 196, 248, 92),
        'highlight_rim': (240, 234, 255, 190),
        'accent': '#DBC7FF',
        'accent_soft': '#2B204A',
        'accent_secondary': '#E2E8F0',
        'text_primary': '#F8F6FF',
        'text_secondary': '#E5DDF9',
        'text_muted': '#D1C8EE',
        'pill_bg': '#36275C',
        'pill_text': '#ECE5FF',
        'bar_bg': '#2E244C',
        'holo_edge': (70, 48, 114, 220),
        'holo_sweep': (222, 208, 255),
        'holo_rim': (176, 144, 246, 205),
        'label': '万花',
        'icon_name': '万花',
        'variant': ''},
 '唐门': {'school': '唐门',
        'short': '唐',
        'tagline': '玄靛千机',
        'mode': 'dark',
        'material': 'tinted',
        'motif': 'orbit',
        'bg_top': (7, 20, 48),
        'bg_bottom': (12, 38, 86),
        'glows': ((0.78, 0.2, 0.54, (36, 126, 244), 124),
                  (0.2, 0.78, 0.52, (22, 88, 214), 110),
                  (0.5, 0.48, 0.34, (78, 168, 255), 54)),
        'ribbons': ((58, 152, 252), (124, 196, 255), (222, 242, 255)),
        'panel_fill': (9, 22, 50, 136),
        'subpanel_fill': (230, 244, 255, 22),
        'tint_overlay': (34, 118, 240, 18),
        'border': (166, 212, 255, 102),
        'highlight_rim': (222, 242, 255, 198),
        'accent': '#A6DCFF',
        'accent_soft': '#153364',
        'accent_secondary': '#C6E7FF',
        'text_primary': '#F4FAFF',
        'text_secondary': '#DCF0FF',
        'text_muted': '#CBE4FF',
        'pill_bg': '#163B74',
        'pill_text': '#DCEEFF',
        'bar_bg': '#1A3664',
        'holo_edge': (30, 96, 188, 222),
        'holo_sweep': (196, 232, 255),
        'holo_rim': (92, 178, 255, 212),
        'label': '唐门',
        'icon_name': '唐门',
        'variant': ''},
 '苍云': {'school': '苍云',
        'short': '苍',
        'tagline': '玄铁赤盾',
        'mode': 'dark',
        'material': 'default',
        'motif': 'blade',
        'bg_top': (14, 17, 22),
        'bg_bottom': (28, 32, 40),
        'glows': ((0.78, 0.22, 0.5, (118, 134, 156), 94),
                  (0.2, 0.78, 0.46, (206, 96, 44), 80),
                  (0.54, 0.46, 0.34, (74, 86, 104), 60)),
        'ribbons': ((148, 162, 182), (234, 126, 68), (234, 240, 248)),
        'panel_fill': (16, 20, 26, 92),
        'subpanel_fill': (244, 248, 255, 22),
        'tint_overlay': (120, 134, 154, 10),
        'border': (198, 210, 226, 94),
        'highlight_rim': (238, 244, 252, 190),
        'accent': '#FDBA74',
        'accent_soft': '#2F3540',
        'accent_secondary': '#E2E8F0',
        'text_primary': '#F4F7FA',
        'text_secondary': '#DAE2EC',
        'text_muted': '#C3CEDD',
        'pill_bg': '#343C4A',
        'pill_text': '#EAF1FA',
        'bar_bg': '#2F3744',
        'holo_edge': (64, 72, 86, 225),
        'holo_sweep': (222, 232, 244),
        'holo_rim': (186, 200, 218, 210),
        'label': '苍云',
        'icon_name': '苍云',
        'variant': ''},
 '霸刀': {'school': '霸刀',
        'short': '霸',
        'tagline': '霜紫雷刀',
        'mode': 'dark',
        'material': 'tinted',
        'motif': 'blade',
        'bg_top': (12, 14, 34),
        'bg_bottom': (24, 28, 68),
        'glows': ((0.8, 0.2, 0.5, (92, 112, 232), 98),
                  (0.18, 0.78, 0.46, (52, 162, 228), 86),
                  (0.48, 0.5, 0.34, (82, 86, 210), 62)),
        'ribbons': ((118, 142, 252), (96, 198, 255), (226, 240, 255)),
        'panel_fill': (14, 17, 38, 90),
        'subpanel_fill': (238, 242, 255, 22),
        'tint_overlay': (92, 114, 244, 14),
        'border': (190, 210, 255, 96),
        'highlight_rim': (226, 238, 255, 194),
        'accent': '#C3CDFF',
        'accent_soft': '#242B64',
        'accent_secondary': '#93DCFD',
        'text_primary': '#F4F7FF',
        'text_secondary': '#DCE4FC',
        'text_muted': '#C6D1F4',
        'pill_bg': '#2B3578',
        'pill_text': '#E4ECFF',
        'bar_bg': '#283168',
        'holo_edge': (58, 72, 152, 220),
        'holo_sweep': (204, 224, 255),
        'holo_rim': (132, 162, 255, 210),
        'label': '霸刀',
        'icon_name': '霸刀',
        'variant': ''},
 '凌雪阁': {'school': '凌雪阁',
         'short': '凌',
         'tagline': '隐龙绯刃',
         'mode': 'dark',
         'material': 'default',
         'motif': 'blade',
         'bg_top': (10, 12, 20),
         'bg_bottom': (18, 12, 24),
         'glows': ((0.16, 0.18, 0.5, (94, 110, 148), 96),
                   (0.84, 0.2, 0.46, (214, 30, 72), 92),
                   (0.5, 0.78, 0.52, (66, 78, 108), 86),
                   (0.18, 0.84, 0.4, (176, 24, 86), 60)),
         'ribbons': ((244, 63, 94), (203, 213, 225), (255, 196, 210)),
         'panel_fill': (14, 18, 28, 88),
         'subpanel_fill': (255, 255, 255, 22),
         'tint_overlay': (200, 220, 255, 10),
         'border': (226, 232, 240, 92),
         'highlight_rim': (255, 255, 255, 198),
         'accent': '#FFA1B2',
         'accent_soft': '#42182B',
         'accent_secondary': '#CBD5E1',
         'text_primary': '#FFF5F7',
         'text_secondary': '#E8DCE4',
         'text_muted': '#C8D2E2',
         'pill_bg': '#45182C',
         'pill_text': '#FFE4EC',
         'bar_bg': '#2B3244',
         'holo_edge': (122, 24, 42, 225),
         'holo_sweep': (255, 196, 208),
         'holo_rim': (244, 82, 112, 210),
         'label': '凌雪阁',
         'icon_name': '凌雪阁',
         'variant': ''},
 '衍天宗': {'school': '衍天宗',
         'short': '衍',
         'tagline': '星穹太玄',
         'mode': 'dark',
         'material': 'tinted',
         'motif': 'orbit',
         'bg_top': (26, 12, 58),
         'bg_bottom': (46, 20, 96),
         'glows': ((0.76, 0.22, 0.56, (158, 92, 255), 132),
                   (0.2, 0.78, 0.52, (118, 62, 232), 116),
                   (0.48, 0.44, 0.3, (242, 204, 96), 44)),
         'ribbons': ((176, 118, 255), (245, 208, 102), (244, 232, 255)),
         'panel_fill': (24, 12, 54, 138),
         'subpanel_fill': (244, 234, 255, 22),
         'tint_overlay': (146, 84, 248, 18),
         'border': (222, 198, 255, 104),
         'highlight_rim': (246, 236, 255, 200),
         'accent': '#E8CEFF',
         'accent_soft': '#3A1F70',
         'accent_secondary': '#FDE047',
         'text_primary': '#FAF7FF',
         'text_secondary': '#EFE6FF',
         'text_muted': '#E2D4FF',
         'pill_bg': '#442480',
         'pill_text': '#F5EBFF',
         'bar_bg': '#3A226E',
         'holo_edge': (124, 72, 224, 225),
         'holo_sweep': (238, 222, 255),
         'holo_rim': (188, 142, 255, 215),
         'label': '衍天宗',
         'icon_name': '衍天宗',
         'variant': ''},
 '刀宗': {'school': '刀宗',
        'short': '刀',
        'tagline': '此心问刃 · 断浪斩尘',
        'honor_badge': '★ 2023 贴吧成男人气第一',
        'mode': 'dark',
        'material': 'clear',
        'motif': 'blade',
        'bg_top': (132, 198, 242),
        'bg_bottom': (12, 34, 66),
        'glows': ((0.16, 0.16, 0.52, (164, 220, 255), 112), (0.85, 0.85, 0.56, (10, 30, 62), 148)),
        'ribbons': ((168, 218, 255), (68, 134, 218), (244, 251, 255)),
        'panel_fill': (12, 34, 62, 92),
        'subpanel_fill': (16, 44, 78, 76),
        'tint_overlay': (56, 132, 206, 8),
        'border': (196, 232, 255, 178),
        'highlight_rim': (244, 252, 255, 242),
        'accent': '#9ED8FF',
        'accent_soft': '#1B426B',
        'accent_secondary': '#E2F4FF',
        'text_primary': '#FFFFFF',
        'text_secondary': '#EAF6FF',
        'text_muted': '#D4EAFC',
        'pill_bg': '#153D66',
        'pill_text': '#ECF7FF',
        'bar_bg': '#1E4772',
        'holo_edge': (56, 128, 198, 226),
        'holo_sweep': (224, 244, 255),
        'holo_rim': (154, 210, 252, 228),
        'label': '刀宗',
        'icon_name': '刀宗',
        'variant': ''},
 '天策': {'school': '天策',
        'short': '策',
        'tagline': '铁甲朱旗',
        'mode': 'dark',
        'material': 'default',
        'motif': 'ember',
        'bg_top': (17, 18, 22),
        'bg_bottom': (28, 24, 26),
        'glows': ((0.2, 0.18, 0.5, (104, 112, 128), 90),
                  (0.82, 0.24, 0.46, (206, 54, 44), 92),
                  (0.5, 0.8, 0.46, (164, 108, 42), 72)),
        'ribbons': ((222, 72, 62), (168, 176, 192), (255, 214, 190)),
        'panel_fill': (18, 19, 24, 92),
        'subpanel_fill': (255, 246, 244, 22),
        'tint_overlay': (196, 56, 48, 10),
        'border': (234, 178, 172, 90),
        'highlight_rim': (255, 224, 216, 190),
        'accent': '#FFA49C',
        'accent_soft': '#4A2220',
        'accent_secondary': '#FCD34D',
        'text_primary': '#FFF6F5',
        'text_secondary': '#F2DBD8',
        'text_muted': '#D8C2C4',
        'pill_bg': '#522220',
        'pill_text': '#FFD8D4',
        'bar_bg': '#3A3134',
        'holo_edge': (128, 34, 30, 225),
        'holo_sweep': (255, 204, 190),
        'holo_rim': (242, 92, 78, 205),
        'label': '天策',
        'icon_name': '天策',
        'variant': ''},
 '五毒': {'school': '五毒',
        'short': '毒',
        'tagline': '苗疆幽蛊',
        'mode': 'dark',
        'material': 'tinted',
        'motif': 'silk',
        'bg_top': (20, 10, 38),
        'bg_bottom': (32, 16, 58),
        'glows': ((0.76, 0.2, 0.5, (168, 85, 247), 96),
                  (0.2, 0.72, 0.5, (124, 58, 212), 88),
                  (0.52, 0.46, 0.36, (148, 72, 226), 64)),
        'ribbons': ((186, 114, 252), (144, 82, 232), (236, 218, 255)),
        'panel_fill': (22, 13, 42, 152),
        'subpanel_fill': (242, 232, 255, 22),
        'tint_overlay': (138, 72, 216, 10),
        'border': (216, 188, 252, 104),
        'highlight_rim': (242, 228, 255, 200),
        'accent': '#E6BCFF',
        'accent_soft': '#3B1F62',
        'accent_secondary': '#C4B5FD',
        'text_primary': '#FAF5FF',
        'text_secondary': '#EFE8FD',
        'text_muted': '#E3DAF8',
        'pill_bg': '#3C2264',
        'pill_text': '#F0DEFF',
        'bar_bg': '#3A2664',
        'holo_edge': (122, 54, 198, 225),
        'holo_sweep': (238, 224, 255),
        'holo_rim': (186, 134, 252, 212),
        'label': '五毒',
        'icon_name': '五毒',
        'variant': ''},
 '丐帮': {'school': '丐帮',
        'short': '丐',
        'tagline': '烈酒琥珀',
        'mode': 'dark',
        'material': 'default',
        'motif': 'ember',
        'bg_top': (18, 12, 8),
        'bg_bottom': (38, 24, 12),
        'glows': ((0.78, 0.22, 0.5, (212, 134, 46), 92),
                  (0.22, 0.78, 0.46, (152, 88, 32), 82),
                  (0.52, 0.46, 0.34, (176, 108, 36), 54)),
        'ribbons': ((226, 152, 62), (246, 202, 108), (255, 236, 194)),
        'panel_fill': (20, 14, 10, 92),
        'subpanel_fill': (255, 248, 238, 22),
        'tint_overlay': (196, 122, 42, 10),
        'border': (238, 198, 148, 90),
        'highlight_rim': (255, 232, 192, 190),
        'accent': '#FCD34D',
        'accent_soft': '#472E16',
        'accent_secondary': '#FEF08A',
        'text_primary': '#FFF9F2',
        'text_secondary': '#F2DFC8',
        'text_muted': '#DEC8B0',
        'pill_bg': '#523519',
        'pill_text': '#FFE5C4',
        'bar_bg': '#402D1C',
        'holo_edge': (122, 74, 26, 225),
        'holo_sweep': (255, 224, 168),
        'holo_rim': (236, 164, 78, 205),
        'label': '丐帮',
        'icon_name': '丐帮',
        'variant': ''},
 '无相楼': {'school': '无相楼',
         'short': '相',
         'tagline': '绯金戏影',
         'mode': 'dark',
         'material': 'tinted',
         'motif': 'silk',
         'bg_top': (18, 8, 18),
         'bg_bottom': (38, 14, 36),
         'glows': ((0.78, 0.2, 0.5, (198, 72, 162), 94),
                   (0.2, 0.78, 0.46, (216, 158, 66), 82),
                   (0.52, 0.48, 0.34, (144, 44, 122), 58)),
         'ribbons': ((218, 96, 186), (244, 192, 98), (255, 228, 246)),
         'panel_fill': (20, 10, 20, 90),
         'subpanel_fill': (255, 242, 250, 22),
         'tint_overlay': (196, 68, 164, 14),
         'border': (242, 180, 228, 94),
         'highlight_rim': (255, 226, 244, 194),
         'accent': '#FBB2E6',
         'accent_soft': '#4A1C44',
         'accent_secondary': '#FDE047',
         'text_primary': '#FFF5FC',
         'text_secondary': '#F5DAF0',
         'text_muted': '#DFC0D9',
         'pill_bg': '#592252',
         'pill_text': '#FFE0F5',
         'bar_bg': '#441E40',
         'holo_edge': (122, 36, 108, 225),
         'holo_sweep': (255, 210, 242),
         'holo_rim': (232, 116, 202, 208),
         'label': '无相楼',
         'icon_name': '无相楼',
         'variant': ''}}

KUNGFU_UI_PROFILES: dict[str, dict[str, Any]] = {'紫霞功': {'school': '纯阳',
         'variant': '气纯',
         'kungfu': '紫霞功',
         'label': '气纯',
         'icon_name': '紫霞功',
         'short': '气',
         'tagline': '紫霞云岚',
         'mode': 'light',
         'material': 'tinted',
         'motif': 'orbit',
         'bg_top': (236, 232, 255),
         'bg_bottom': (210, 218, 252),
         'glows': ((0.18, 0.16, 0.54, (255, 253, 255), 202),
                   (0.82, 0.22, 0.52, (162, 152, 252), 132),
                   (0.46, 0.78, 0.54, (242, 244, 255), 165),
                   (0.84, 0.84, 0.42, (118, 198, 252), 92)),
         'ribbons': ((156, 146, 248), (132, 206, 252), (255, 255, 255)),
         'panel_fill': (252, 251, 255, 64),
         'subpanel_fill': (255, 255, 255, 92),
         'tint_overlay': (91, 76, 226, 14),
         'border': (250, 248, 255, 174),
         'highlight_rim': (255, 255, 255, 246),
         'accent': '#4938CC',
         'accent_soft': '#ECE9FF',
         'accent_secondary': '#0284C7',
         'text_primary': '#16113A',
         'text_secondary': '#332B66',
         'text_muted': '#443C78',
         'pill_bg': '#E5E0FF',
         'pill_text': '#35269E',
         'bar_bg': '#CCC6F2',
         'holo_edge': (84, 70, 198, 215),
         'holo_sweep': (234, 232, 255),
         'holo_rim': (180, 174, 252, 215)},
 '太虚剑意': {'school': '纯阳',
          'variant': '剑纯',
          'kungfu': '太虚剑意',
          'label': '剑纯',
          'icon_name': '太虚剑意',
          'short': '剑',
          'tagline': '太虚霜锋',
          'mode': 'light',
          'material': 'clear',
          'motif': 'blade',
          'bg_top': (240, 246, 254),
          'bg_bottom': (214, 228, 246),
          'glows': ((0.76, 0.18, 0.56, (255, 255, 255), 212),
                    (0.22, 0.78, 0.5, (186, 212, 245), 140),
                    (0.54, 0.5, 0.36, (152, 188, 236), 62)),
          'ribbons': ((142, 182, 232), (218, 234, 252), (255, 255, 255)),
          'panel_fill': (249, 252, 255, 58),
          'subpanel_fill': (255, 255, 255, 90),
          'tint_overlay': (68, 120, 198, 10),
          'border': (255, 255, 255, 188),
          'highlight_rim': (255, 255, 255, 248),
          'accent': '#1E56A0',
          'accent_soft': '#E4EFFB',
          'accent_secondary': '#4A7EC7',
          'text_primary': '#142642',
          'text_secondary': '#2D4870',
          'text_muted': '#3F5C86',
          'pill_bg': '#DCEAF9',
          'pill_text': '#174582',
          'bar_bg': '#CBDCEF',
          'holo_edge': (46, 94, 158, 210),
          'holo_sweep': (232, 244, 255),
          'holo_rim': (182, 214, 252, 215)}}

SCHOOL_ALIAS_MAP: dict[str, str] = {'纯阳宫': '纯阳',
 '少林寺': '少林',
 '万花谷': '万花',
 '花谷': '万花',
 '天策府': '天策',
 '七秀坊': '七秀',
 '秀坊': '七秀',
 '藏剑山庄': '藏剑',
 '五毒教': '五毒',
 '唐家堡': '唐门',
 '长歌门': '长歌',
 '霸刀山庄': '霸刀',
 '凌雪': '凌雪阁',
 '衍天': '衍天宗',
 '药宗': '北天药宗',
 '万灵': '万灵山庄',
 '无相': '无相楼',
 '江湖': '大侠',
 '通用': '大侠',
 '散人': '大侠',
 '无门派': '大侠'}

KUNGFU_TO_SCHOOL_MAP: dict[str, str] = {'紫霞功': '纯阳',
 '太虚剑意': '纯阳',
 '易筋经': '少林',
 '洗髓经': '少林',
 '离经易道': '万花',
 '花间游': '万花',
 '傲血战意': '天策',
 '铁牢律': '天策',
 '冰心诀': '七秀',
 '云裳心经': '七秀',
 '问水诀': '藏剑',
 '山居剑意': '藏剑',
 '毒经': '五毒',
 '补天诀': '五毒',
 '惊羽诀': '唐门',
 '天罗诡道': '唐门',
 '焚影圣诀': '明教',
 '明尊琉璃体': '明教',
 '笑尘诀': '丐帮',
 '分山劲': '苍云',
 '铁骨衣': '苍云',
 '莫问': '长歌',
 '相知': '长歌',
 '北傲诀': '霸刀',
 '凌海诀': '蓬莱',
 '隐龙诀': '凌雪阁',
 '太玄经': '衍天宗',
 '无方': '北天药宗',
 '灵素': '北天药宗',
 '孤锋诀': '刀宗',
 '山海心诀': '万灵山庄',
 '周天功': '段氏',
 '幽罗引': '无相楼'}

_KUNGFU_PROFILE_ALIASES: dict[str, str] = {
    "紫霞功": "紫霞功",
    "气纯": "紫霞功",
    "紫霞": "紫霞功",
    "太虚剑意": "太虚剑意",
    "剑纯": "太虚剑意",
    "太虚": "太虚剑意",
}

_SCHOOL_FORCE_ID_MAP: dict[str, int] = {
    "大侠": 0,
    "少林": 1,
    "万花": 2,
    "天策": 3,
    "纯阳": 4,
    "七秀": 5,
    "五毒": 6,
    "唐门": 7,
    "藏剑": 8,
    "丐帮": 9,
    "明教": 10,
    "苍云": 21,
    "长歌": 22,
    "霸刀": 23,
    "蓬莱": 24,
    "凌雪阁": 25,
    "衍天宗": 211,
    "北天药宗": 212,
    "刀宗": 213,
    "万灵山庄": 214,
    "段氏": 215,
    "无相楼": 39,
}

SCHOOL_ICON_URL_MAP: dict[str, str] = {
    name: (
        f"https://img.jx3box.com/image/school/{force_id}.png"
        if name == "无相楼"
        else f"https://img.jx3box.com/image/force/{force_id}.png"
    )
    for name, force_id in _SCHOOL_FORCE_ID_MAP.items()
}

KUNGFU_ICON_URL_MAP: dict[str, str] = {
    "紫霞功": "https://img.jx3box.com/image/xf/10014.png",
    "太虚剑意": "https://img.jx3box.com/image/xf/10015.png",
    "易筋经": "https://img.jx3box.com/image/xf/10003.png",
    "洗髓经": "https://img.jx3box.com/image/xf/10002.png",
    "离经易道": "https://img.jx3box.com/image/xf/10028.png",
    "花间游": "https://img.jx3box.com/image/xf/10021.png",
    "傲血战意": "https://img.jx3box.com/image/xf/10026.png",
    "铁牢律": "https://img.jx3box.com/image/xf/10062.png",
    "冰心诀": "https://img.jx3box.com/image/xf/10081.png",
    "云裳心经": "https://img.jx3box.com/image/xf/10080.png",
    "问水诀": "https://img.jx3box.com/image/xf/10144.png",
    "山居剑意": "https://img.jx3box.com/image/xf/10145.png",
    "毒经": "https://img.jx3box.com/image/xf/10175.png",
    "补天诀": "https://img.jx3box.com/image/xf/10176.png",
    "惊羽诀": "https://img.jx3box.com/image/xf/10224.png",
    "天罗诡道": "https://img.jx3box.com/image/xf/10225.png",
    "焚影圣诀": "https://img.jx3box.com/image/xf/10242.png",
    "明尊琉璃体": "https://img.jx3box.com/image/xf/10243.png",
    "笑尘诀": "https://img.jx3box.com/image/xf/10268.png",
    "分山劲": "https://img.jx3box.com/image/xf/10390.png",
    "铁骨衣": "https://img.jx3box.com/image/xf/10389.png",
    "莫问": "https://img.jx3box.com/image/xf/10447.png",
    "相知": "https://img.jx3box.com/image/xf/10448.png",
    "北傲诀": "https://img.jx3box.com/image/xf/10464.png",
    "凌海诀": "https://img.jx3box.com/image/xf/10533.png",
    "隐龙诀": "https://img.jx3box.com/image/xf/10585.png",
    "太玄经": "https://img.jx3box.com/image/xf/10615.png",
    "无方": "https://img.jx3box.com/image/xf/10627.png",
    "灵素": "https://img.jx3box.com/image/xf/10626.png",
    "孤锋诀": "https://img.jx3box.com/image/xf/10698.png",
    "山海心诀": "https://img.jx3box.com/image/xf/10756.png",
    "周天功": "https://img.jx3box.com/image/xf/10786.png",
    "幽罗引": "https://img.jx3box.com/image/xf/10821.png",
}

_KUNGFU_SHORT_ALIASES: dict[str, str] = {
    "气纯": "紫霞功",
    "紫霞": "紫霞功",
    "剑纯": "太虚剑意",
    "太虚": "太虚剑意",
    "易筋": "易筋经",
    "洗髓": "洗髓经",
    "洗髓t": "洗髓经",
    "花间": "花间游",
    "离经": "离经易道",
    "奶花": "离经易道",
    "傲血": "傲血战意",
    "铁牢": "铁牢律",
    "策t": "铁牢律",
    "冰心": "冰心诀",
    "云裳": "云裳心经",
    "奶秀": "云裳心经",
    "问水": "问水诀",
    "山居": "山居剑意",
    "补天": "补天诀",
    "奶毒": "补天诀",
    "惊羽": "惊羽诀",
    "鲸鱼": "惊羽诀",
    "天罗": "天罗诡道",
    "田螺": "天罗诡道",
    "焚影": "焚影圣诀",
    "明尊": "明尊琉璃体",
    "明t": "明尊琉璃体",
    "喵t": "明尊琉璃体",
    "笑尘": "笑尘诀",
    "分山": "分山劲",
    "铁骨": "铁骨衣",
    "苍t": "铁骨衣",
    "奶歌": "相知",
    "北傲": "北傲诀",
    "凌海": "凌海诀",
    "隐龙": "隐龙诀",
    "太玄": "太玄经",
    "药奶": "灵素",
    "孤锋": "孤锋诀",
    "山海": "山海心诀",
    "周天": "周天功",
    "幽罗": "幽罗引",
}


def _strip_wu_suffix(token: str) -> str:
    cleaned = token.strip()
    if cleaned.endswith("·悟"):
        return cleaned[:-2].strip()
    if cleaned.endswith("悟") and len(cleaned) > 2:
        return cleaned[:-1].strip()
    return cleaned


def resolve_sect_icon_url(name: str | None, *, prefer_kungfu: bool = True) -> str:
    """根据门派名、心法名、简称或复合文本解析官方公开图标 URL（JX3BOX CDN）。

    - 传入具体心法名或心法简称（如 `'紫霞功'` / `'气纯'` / `'云裳心经'` / `'孤锋诀·悟'`）且 `prefer_kungfu=True` 时，
      优先返回对应心法官方图标 URL（`https://img.jx3box.com/image/xf/<id>.png`）；
    - 传入门派名或门派别名（如 `'七秀'` / `'刀宗'` / `'无相楼'` / `'药宗'`）或 `prefer_kungfu=False` 时，
      返回对应门派官方大徽标 URL（`https://img.jx3box.com/image/force/<id>.png`，无相楼为 `/school/39.png`）。
    """
    if not name:
        return SCHOOL_ICON_URL_MAP["大侠"]
    cleaned = str(name).strip()
    if not cleaned:
        return SCHOOL_ICON_URL_MAP["大侠"]

    tokens = [cleaned] + [
        t.strip()
        for t in re.split(r"[·/\s()（）\[\]【】\-|,，：:]+", cleaned)
        if t.strip()
    ]
    if prefer_kungfu:
        for tok in tokens:
            norm = _strip_wu_suffix(tok)
            if norm in KUNGFU_ICON_URL_MAP:
                return KUNGFU_ICON_URL_MAP[norm]
            mapped_xf = _KUNGFU_SHORT_ALIASES.get(norm.lower())
            if mapped_xf and mapped_xf in KUNGFU_ICON_URL_MAP:
                return KUNGFU_ICON_URL_MAP[mapped_xf]

    for tok in tokens:
        norm = _strip_wu_suffix(tok)
        if norm in SCHOOL_ICON_URL_MAP:
            return SCHOOL_ICON_URL_MAP[norm]
        if norm in SCHOOL_ALIAS_MAP and SCHOOL_ALIAS_MAP[norm] in SCHOOL_ICON_URL_MAP:
            return SCHOOL_ICON_URL_MAP[SCHOOL_ALIAS_MAP[norm]]

    profile = resolve_sect_ui_profile(cleaned)
    if prefer_kungfu:
        icon_name = str(profile.get("icon_name") or "").strip()
        if icon_name in KUNGFU_ICON_URL_MAP:
            return KUNGFU_ICON_URL_MAP[icon_name]
    school = str(profile.get("school") or "大侠").strip()
    return SCHOOL_ICON_URL_MAP.get(school, SCHOOL_ICON_URL_MAP["大侠"])


def resolve_school_icon_url(name: str | None) -> str:
    """始终解析为门派官方大徽标 URL（适合居中 440px 喷砂大水印与顶栏门派徽印）。"""
    return resolve_sect_icon_url(name, prefer_kungfu=False)


def contrast_text_for_rgb(rgb: tuple[int, int, int]) -> str:
    """按 sRGB 相对亮度返回高对比前景色（#111827 或 #FFFFFF），杜绝高亮徽标上硬编码白字。"""
    def _lin(c: int) -> float:
        s = max(0.0, min(1.0, c / 255.0))
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    luma = 0.2126 * _lin(int(rgb[0])) + 0.7152 * _lin(int(rgb[1])) + 0.0722 * _lin(int(rgb[2]))
    return "#111827" if luma > 0.36 else "#FFFFFF"


def resolve_sect_ui_profile(name: str | None) -> dict[str, Any]:
    """根据门派名、心法名、简称或复合文本（如 '纯阳·紫霞功'）解析对应主题配置。"""
    if not name:
        return dict(SECT_UI_PROFILES["大侠"])
    cleaned = str(name).strip()
    if not cleaned:
        return dict(SECT_UI_PROFILES["大侠"])

    tokens = [cleaned] + [t.strip() for t in re.split(r"[·/\s()（）\[\]【】\-|,，：:]+", cleaned) if t.strip()]
    for tok in tokens:
        norm = _strip_wu_suffix(tok)
        if norm in _KUNGFU_PROFILE_ALIASES:
            return dict(KUNGFU_UI_PROFILES[_KUNGFU_PROFILE_ALIASES[norm]])
    for tok in tokens:
        norm = _strip_wu_suffix(tok)
        if norm in KUNGFU_TO_SCHOOL_MAP:
            mapped = KUNGFU_TO_SCHOOL_MAP[norm]
            if mapped in SECT_UI_PROFILES:
                profile = dict(SECT_UI_PROFILES[mapped])
                profile["icon_name"] = norm
                return profile
        mapped_xf = _KUNGFU_SHORT_ALIASES.get(norm.lower())
        if mapped_xf and mapped_xf in KUNGFU_TO_SCHOOL_MAP:
            mapped = KUNGFU_TO_SCHOOL_MAP[mapped_xf]
            if mapped in SECT_UI_PROFILES:
                profile = dict(SECT_UI_PROFILES[mapped])
                profile["icon_name"] = mapped_xf
                return profile
        if norm in SECT_UI_PROFILES:
            return dict(SECT_UI_PROFILES[norm])
        if norm in SCHOOL_ALIAS_MAP and SCHOOL_ALIAS_MAP[norm] in SECT_UI_PROFILES:
            return dict(SECT_UI_PROFILES[SCHOOL_ALIAS_MAP[norm]])
    for school_key, profile in SECT_UI_PROFILES.items():
        if school_key != "大侠" and school_key in cleaned:
            return dict(profile)
    return dict(SECT_UI_PROFILES["大侠"])


def _make_vertical_wash(size: tuple[int, int], top_rgb: tuple[int, int, int], bot_rgb: tuple[int, int, int]) -> Image.Image:
    width, height = size
    strip = Image.new("RGB", (1, max(2, height)))
    denom = max(1, height - 1)
    strip.putdata([
        (
            round(top_rgb[0] + (bot_rgb[0] - top_rgb[0]) * y / denom),
            round(top_rgb[1] + (bot_rgb[1] - top_rgb[1]) * y / denom),
            round(top_rgb[2] + (bot_rgb[2] - top_rgb[2]) * y / denom),
        )
        for y in range(max(2, height))
    ])
    return strip.resize((width, height), Image.Resampling.BILINEAR).convert("RGBA")


def _composite_soft_glow(
    canvas: Image.Image,
    cx_ratio: float,
    cy_ratio: float,
    radius_ratio: float,
    rgb: tuple[int, int, int],
    peak_alpha: int,
) -> None:
    fw, fh = 160, 128
    denom = max(0.08, radius_ratio * radius_ratio)
    field = Image.new("L", (fw, fh))
    field.putdata([
        round(peak_alpha * exp(-(((x / fw - cx_ratio) ** 2 + (y / fh - cy_ratio) ** 2) / denom)))
        for y in range(fh)
        for x in range(fw)
    ])
    layer = Image.new("RGBA", canvas.size, (*rgb, 255))
    layer.putalpha(field.resize(canvas.size, Image.Resampling.BICUBIC))
    canvas.alpha_composite(layer)


def build_sect_backdrop(size: tuple[int, int], profile: dict[str, Any]) -> Image.Image:
    """生成门派渐变与多层次氛围光晕底图（含刀宗浅天蓝×深海蓝双蓝混搭）。"""
    w, h = size
    if str(profile.get("school") or "") == "刀宗":
        gw, gh = max(32, w // 8), max(32, h // 8)
        grad = Image.new("RGBA", (gw, gh))
        px = grad.load()
        c_light, c_mid, c_dark = (142, 208, 246), (54, 118, 178), (10, 30, 64)
        for y in range(gh):
            ny = y / max(1, gh - 1)
            for x in range(gw):
                nx = x / max(1, gw - 1)
                t = min(1.0, max(0.0, nx * 0.42 + ny * 0.58))
                if t < 0.48:
                    k = t / 0.48
                    col = tuple(int(c_light[i] + (c_mid[i] - c_light[i]) * k) for i in range(3))
                else:
                    k = (t - 0.48) / 0.52
                    col = tuple(int(c_mid[i] + (c_dark[i] - c_mid[i]) * k) for i in range(3))
                px[x, y] = (*col, 255)
        canvas = grad.resize((w, h), Image.Resampling.BICUBIC)
        _composite_soft_glow(canvas, 0.16, 0.14, 0.50, (195, 236, 255), 58)
        _composite_soft_glow(canvas, 0.86, 0.62, 0.48, (120, 195, 242), 40)
        return canvas

    canvas = _make_vertical_wash(size, profile["bg_top"], profile["bg_bottom"])
    for cx_r, cy_r, rad_r, rgb, alpha in profile.get("glows", ()):
        _composite_soft_glow(canvas, cx_r, cy_r, rad_r, rgb, alpha)
    material = profile.get("material", "default")
    if material == "tinted" and "tint_overlay" in profile:
        tint = profile["tint_overlay"]
        canvas.alpha_composite(Image.new("RGBA", size, (tint[0], tint[1], tint[2], max(6, tint[3] // 2))))
    elif material == "clear":
        sheen = (255, 255, 255, 14) if profile.get("mode") == "light" else (210, 232, 255, 12)
        canvas.alpha_composite(Image.new("RGBA", size, sheen))
    return canvas


def _estimate_portrait_subject_x(im: Image.Image) -> dict[str, Any]:
    """轻量级人物脸部/肤色视觉重心检测（纯 Pillow，零新增依赖）。

    在 120px 宽缩略图的上部 y ∈ [8%, 72%] 区域内，基于适配剑三瓷白与暖调肤色的
    YCbCr/RGB 肤色启发式 + 细节对比权重统计列分布，并提取主峰连通簇，返回
    ``detected``、``face_x``、``face_left_x`` 与 ``face_right_x``（均为 0..1 归一化坐标）。
    无足够肤色（背影/重甲/面具/纯景）时平滑回退到默认 ``0.50``。
    """
    rgba = im.convert("RGBA")
    sw, sh = rgba.size
    if sw <= 0 or sh <= 0:
        return {"detected": False, "face_x": 0.50, "face_left_x": 0.35, "face_right_x": 0.65}

    tw = 120
    th = max(24, int(round(tw * sh / max(1, sw))))
    small_rgba = rgba.resize((tw, th), Image.Resampling.BILINEAR)
    small_rgb = small_rgba.convert("RGB")
    small_ycc = small_rgb.convert("YCbCr")
    apx = small_rgba.load()
    rpx = small_rgb.load()
    ypx = small_ycc.load()

    y_start = int(th * 0.08)
    y_end = max(y_start + 1, int(th * 0.72))
    col_w = [0.0] * tw
    skin_hits: list[tuple[int, int, float]] = []
    skin_pixels = 0
    roi_pixels = max(1, tw * (y_end - y_start))

    for y in range(y_start, y_end):
        ny = y / max(1, th - 1)
        if ny < 0.14:
            yw = 0.55 + 0.45 * ((ny - 0.08) / 0.06)
        elif ny <= 0.50:
            yw = 1.0
        else:
            yw = max(0.25, 1.0 - 0.75 * ((ny - 0.50) / 0.22))
        y_prev = max(0, y - 1)
        y_next = min(th - 1, y + 1)
        for x in range(tw):
            if apx[x, y][3] < 128:
                continue
            r, g, b = rpx[x, y]
            yy, cb, cr = ypx[x, y]
            rg = r - g
            rb = r - b
            gb = g - b
            if (
                65 <= yy <= 248
                and 84 <= cb <= 127
                and 134 <= cr <= 170
                and rg >= 10
                and rb >= 14
                and -14 <= gb <= max(26, int(rg * 1.45))
                and rg <= 80
            ):
                # 兼容极淡瓷白肤色与暖调肤色，同时对过饱和红橙服饰降权
                sat_pen = 1.0 if rg <= 48 else max(0.35, 1.0 - (rg - 48) / 52.0)
                x_prev = max(0, x - 1)
                x_next = min(tw - 1, x + 1)
                grad = abs(ypx[x_next, y][0] - ypx[x_prev, y][0]) + abs(ypx[x, y_next][0] - ypx[x, y_prev][0])
                detail_boost = 1.0 + 0.30 * min(1.0, grad / 42.0)
                weight = yw * sat_pen * detail_boost
                col_w[x] += weight
                skin_hits.append((x, y, weight))
                skin_pixels += 1

    skin_ratio = skin_pixels / roi_pixels
    total_w = sum(col_w)
    if skin_ratio < 0.008 or total_w < 6.0:
        return {
            "detected": False,
            "face_x": 0.50,
            "face_left_x": 0.35,
            "face_right_x": 0.65,
            "face_y": 0.28,
            "face_top_y": 0.16,
        }

    # 平滑列分布，锁定主脸部连通簇（排除远离主脸的零星暖色背景/特效噪点）
    smooth = [0.0] * tw
    rad = 4
    for x in range(tw):
        lo, hi = max(0, x - rad), min(tw, x + rad + 1)
        smooth[x] = sum(col_w[lo:hi]) / (hi - lo)
    peak_x = max(range(tw), key=lambda i: smooth[i])
    thresh = smooth[peak_x] * 0.12

    cl_l = peak_x
    gap = 0
    for x in range(peak_x, -1, -1):
        if smooth[x] >= thresh:
            cl_l = x
            gap = 0
        else:
            gap += 1
            if gap > 5:
                break

    cl_r = peak_x
    gap = 0
    for x in range(peak_x, tw):
        if smooth[x] >= thresh:
            cl_r = x
            gap = 0
        else:
            gap += 1
            if gap > 5:
                break

    cluster_w = sum(col_w[cl_l : cl_r + 1])
    if cluster_w <= 1e-6:
        return {
            "detected": False,
            "face_x": 0.50,
            "face_left_x": 0.35,
            "face_right_x": 0.65,
            "face_y": 0.28,
            "face_top_y": 0.16,
        }

    mean_x = sum((x + 0.5) * col_w[x] for x in range(cl_l, cl_r + 1)) / cluster_w / tw

    def _cluster_pct(pct: float) -> float:
        acc = 0.0
        target = cluster_w * pct
        for x in range(cl_l, cl_r + 1):
            acc += col_w[x]
            if acc >= target:
                return (x + 0.5) / tw
        return (cl_r + 0.5) / tw

    # 同步统计主脸部连通簇内的垂直重心与上缘（防长卡头区裁头）
    row_w = [0.0] * th
    for hx, hy, hw in skin_hits:
        if cl_l <= hx <= cl_r:
            row_w[hy] += hw
    row_total = sum(row_w)
    if row_total > 1e-6:
        mean_y = sum((y + 0.5) * row_w[y] for y in range(th)) / row_total / th
        acc_y = 0.0
        top_target = row_total * 0.06
        face_top_y = mean_y
        for y in range(th):
            acc_y += row_w[y]
            if acc_y >= top_target:
                face_top_y = (y + 0.5) / th
                break
    else:
        mean_y = 0.28
        face_top_y = 0.16

    return {
        "detected": True,
        "face_x": max(0.05, min(0.95, mean_x)),
        "face_left_x": max(0.0, min(0.95, _cluster_pct(0.06))),
        "face_right_x": max(0.05, min(1.0, _cluster_pct(0.94))),
        "face_y": max(0.08, min(0.70, mean_y)),
        "face_top_y": max(0.04, min(0.60, face_top_y)),
    }


def _apply_left_portrait_fade(
    im: Image.Image,
    *,
    peak_alpha: float = 0.99,
    right_fade_ratio: float = 0.20,
    top_fade_ratio: float = 0.0,
    bottom_fade_ratio: float = 0.24,
    bottom_end_alpha: float = 0.0,
    smoother: bool = False,
) -> Image.Image:
    """为左侧无框玩家角色名片叠加右缘与底部平滑透明度渐变（smoothstep/smootherstep 零硬边），自然融入门派底色。"""
    w, h = im.size
    if w <= 0 or h <= 0:
        return im.convert("RGBA")
    out = im.convert("RGBA")
    mw, mh = max(16, w // 2), max(16, h // 2)
    mask = Image.new("L", (mw, mh), 255)
    mpx = mask.load()
    bottom_drop = max(0.0, min(1.0, 1.0 - bottom_end_alpha))

    def _ease(u: float) -> float:
        u = max(0.0, min(1.0, u))
        if smoother:
            return u * u * u * (u * (u * 6.0 - 15.0) + 10.0)
        return u * u * (3.0 - 2.0 * u)

    for y in range(mh):
        ny = y / max(1, mh - 1)
        if top_fade_ratio > 0 and ny < top_fade_ratio:
            vy = _ease(ny / max(1e-6, top_fade_ratio))
        elif bottom_fade_ratio > 0 and ny > 1.0 - bottom_fade_ratio:
            vy = 1.0 - bottom_drop * _ease((ny - (1.0 - bottom_fade_ratio)) / max(1e-6, bottom_fade_ratio))
        else:
            vy = 1.0
        for x in range(mw):
            nx = x / max(1, mw - 1)
            if right_fade_ratio > 0 and nx > 1.0 - right_fade_ratio:
                vx = max(0.0, 1.0 - _ease((nx - (1.0 - right_fade_ratio)) / max(1e-6, right_fade_ratio)))
            else:
                vx = 1.0
            mpx[x, y] = max(0, min(255, int(round(255.0 * peak_alpha * vy * vx))))
    fade_full = mask.resize((w, h), Image.Resampling.BILINEAR)
    out.putalpha(ImageChops.multiply(out.getchannel("A"), fade_full))
    return out


def _composite_hero_ambient_backdrop(
    canvas: Image.Image,
    src: Image.Image,
    profile: dict[str, Any],
    *,
    subject: dict[str, Any],
    backdrop_strength: float | None = None,
    backdrop_blur: float = 20.0,
    backdrop_height: int | None = None,
) -> None:
    """Layer 1：人物全景氛围背景（等比 cover 铺底 + 柔和微虚化 + 明暗自适应门派色融合，零硬边）。"""
    w, h = canvas.size
    sw, sh = src.size
    if w <= 0 or h <= 0 or sw <= 0 or sh <= 0:
        return

    is_dark = profile.get("mode") == "dark"
    if backdrop_strength is None:
        eff_strength = 0.56 if is_dark else 0.50
    else:
        eff_strength = max(0.0, min(1.0, float(backdrop_strength)))
    if eff_strength <= 1e-3:
        return

    if backdrop_height is not None:
        bg_h = max(120, min(h, int(backdrop_height)))
    else:
        max_full_h = int(round(w * 2.25))
        bg_h = h if h <= max_full_h else min(h, max_full_h)
    has_bottom_fade = bg_h < h

    # 降采样 1/2 做轻度放大 cover 与高斯虚化，画质丝滑且大幅降低 CPU 耗时
    dw = max(64, w // 2)
    dh = max(64, bg_h // 2)
    # 轻微放大 1.18× 并将人物重心柔偏左中（与上层主体同向呼应），彻底避免右侧出现突兀的“重影第二张脸”
    cover_scale = max(dw / sw, dh / sh) * 1.18
    bw = max(dw, int(round(sw * cover_scale)))
    bh = max(dh, int(round(sh * cover_scale)))
    resized = src.resize((bw, bh), Image.Resampling.BILINEAR)

    face_x = float(subject.get("face_x", 0.50))
    face_y = float(subject.get("face_y", 0.34))
    cx0 = max(0, min(bw - dw, int(round(face_x * bw - dw * 0.34))))
    cy0 = max(0, min(bh - dh, int(round(face_y * bh - dh * 0.26))))
    cropped = resized.crop((cx0, cy0, cx0 + dw, cy0 + dh))

    # 透明立绘先铺在门派渐变基色上再虚化，杜绝黑边光晕
    bg_top = tuple(int(c) for c in profile.get("bg_top", (245, 247, 250))[:3])
    bg_bottom = tuple(int(c) for c in profile.get("bg_bottom", (226, 232, 240))[:3])
    sect_wash = _make_vertical_wash((dw, dh), bg_top, bg_bottom).convert("RGB")
    if cropped.mode == "RGBA":
        base_rgba = sect_wash.convert("RGBA")
        base_rgba.alpha_composite(cropped)
        work_rgb = base_rgba.convert("RGB")
    else:
        work_rgb = cropped.convert("RGB")

    # 按画布宽度等比自适应景深虚化，消除人物五官重影，保留纯粹电影氛围光晕与衣袂色韵
    eff_blur_canvas = max(0.0, float(backdrop_blur)) * max(1.15, min(1.75, w / 860.0))
    blur_px = eff_blur_canvas * (dw / max(1.0, float(w)))
    if blur_px > 0.2:
        work_rgb = work_rgb.filter(ImageFilter.GaussianBlur(radius=blur_px))
    work_rgb = ImageEnhance.Color(work_rgb).enhance(1.18 if not is_dark else 1.16)

    # 自适应明暗门派色融合：
    # - 浅色门派先做柔和暗部提亮（滤色 Screen 柔化深色衣裙暗斑）再轻融门派浅底，保通透粉白不发脏发灰；
    # - 深色门派按平均亮度柔和压暗高光并融入门派深底，保深邃氛围与白字高对比。
    tiny_l = work_rgb.resize((16, 16), Image.Resampling.BILINEAR).convert("L")
    l_data = list(tiny_l.getdata())
    mean_luma = (sum(l_data) / len(l_data)) if l_data else 128.0
    if not is_dark:
        dim_scale = 0.44 if mean_luma >= 150.0 else min(0.58, 0.44 + (150.0 - mean_luma) / 360.0)
        sect_screen_base = sect_wash.point(lambda v: int(round(v * dim_scale)))
        lifted = ImageChops.screen(work_rgb, sect_screen_base)
        lift_mix = 0.22 if mean_luma >= 155.0 else min(0.36, 0.22 + (155.0 - mean_luma) / 320.0)
        harmonized = Image.blend(lifted, sect_wash, lift_mix)
    else:
        tone_t = 0.18 if mean_luma <= 115.0 else min(0.48, 0.18 + (mean_luma - 115.0) / 230.0)
        harmonized = Image.blend(work_rgb, sect_wash, tone_t)

    # 纵向呼吸透明度曲线：超长卡底端 C2 平滑渐隐至 0，常规整卡底端轻微收柔衬托页脚
    def _smootherstep(u: float) -> float:
        u = max(0.0, min(1.0, u))
        return u * u * u * (u * (u * 6.0 - 15.0) + 10.0)

    strip = Image.new("L", (1, dh))
    strip_vals: list[int] = []
    for y in range(dh):
        ny = y / max(1, dh - 1)
        if has_bottom_fade:
            fade_start = 0.70
            vy = 1.0 if ny <= fade_start else (1.0 - _smootherstep((ny - fade_start) / (1.0 - fade_start)))
        else:
            vy = 1.0 if ny <= 0.68 else (1.0 - 0.22 * _smootherstep((ny - 0.68) / 0.32))
        strip_vals.append(max(0, min(255, int(round(255.0 * eff_strength * vy)))))
    strip.putdata(strip_vals)

    layer1_rgb = harmonized.resize((w, bg_h), Image.Resampling.BICUBIC).convert("RGBA")
    layer1_alpha = strip.resize((w, bg_h), Image.Resampling.BILINEAR)
    layer1_rgb.putalpha(layer1_alpha)
    canvas.alpha_composite(layer1_rgb, (0, 0))


def composite_role_portrait_blend(
    canvas: Image.Image,
    profile: dict[str, Any],
    *,
    mid_center: tuple[int, int] | None = None,
    card_left: int = 523,
    left_portrait: Image.Image | None = None,
    portrait_bottom_fade: float = 0.24,
    mode: str = "column",
    hero_height: int | None = None,
    portrait_width: int | None = None,
    bottom_fade: bool | None = None,
    right_fade_ratio: float | None = None,
    top_fade_ratio: float = 0.0,
    peak_alpha: float = 0.99,
    top_offset: int = 0,
    draw_center_emblem: bool | None = None,
    backdrop_strength: float | None = None,
    backdrop_blur: float = 20.0,
    backdrop_height: int | None = None,
    portrait_scale: float = 1.0,
) -> None:
    """全门派角色卡背景嵌合层：支持 ``column``（/属性 左整栏，严格不变）与 ``hero``（双层全景人物氛围背景 + 放大主体无边框嵌合）。

    - ``mode="column"``（默认）：100% 保持既有 ``/属性`` 左侧整栏名片 + ``mid_center`` 门派徽记同心环一字不改。
    - ``mode="hero"``：面向非属性个人角色卡（资历诊断、秘境缺口、单本作业、奇遇、战绩、烟花、副本CD、角色详情等）：
      1. **Layer 1（全景人物氛围背景）**：等比 cover 放大名片铺底 + 柔和微虚化（默认 ``backdrop_blur=20``）+ 明暗自适应门派色融合；
      2. **Layer 2（放大清晰人物主体无边框嵌合）**：
         - 中/横幅卡（画布高 ``<= 1100px``）：默认纵贯 85%–100% 画布高、宽度延伸至 48%–60% 画布宽，右缘 C2 渐隐融入 Layer 1；
         - 长卡（画布高 ``> 1100px``）：默认放大至 780–1100px 高、宽度延伸至 48%–58% 画布宽，右缘与底缘双向 C2 渐隐融入 Layer 1；
         - 保持智能人脸重心构图与高发冠保护，确保面部清晰完整、不裁头、零硬边。
    """
    w, h = canvas.size
    is_hero = str(mode or "column").strip().lower() == "hero"

    if left_portrait is not None:
        src = left_portrait.convert("RGBA")
        sw, sh = src.size
        if sw > 0 and sh > 0:
            if is_hero:
                subject = _estimate_portrait_subject_x(src)
                detected = bool(subject["detected"])
                face_x = float(subject["face_x"])
                face_right_x = float(subject["face_right_x"])
                face_top_y = float(subject.get("face_top_y", 0.16))

                # Layer 1：人物全景氛围背景铺底
                _composite_hero_ambient_backdrop(
                    canvas,
                    src,
                    profile,
                    subject=subject,
                    backdrop_strength=backdrop_strength,
                    backdrop_blur=backdrop_blur,
                    backdrop_height=backdrop_height,
                )

                # Layer 2：显著放大的清晰人物主体无边框嵌合
                p_scale = max(0.65, min(1.45, float(portrait_scale)))
                y_off = max(0, min(h - 1, int(top_offset)))
                avail_h = max(1, h - y_off)
                is_compact = h <= 1100

                if hero_height is not None:
                    p_h = max(120, min(avail_h, int(round(int(hero_height) * p_scale))))
                elif is_compact:
                    p_h = max(120, min(avail_h, int(round(avail_h * p_scale))))
                else:
                    auto_h = max(800, min(1080, int(round(max(w * 0.72, h * 0.52)))))
                    p_h = max(120, min(avail_h, int(round(auto_h * p_scale))))

                nat_w = sw * (p_h / max(1, sh))
                if portrait_width is not None:
                    p_w = max(160, min(w, int(round(int(portrait_width) * p_scale))))
                else:
                    w_ratio = 0.56 if is_compact else 0.54
                    target_w = int(round(w * w_ratio * p_scale))
                    min_fade_w = int(card_left) + max(160, int(round(w * 0.14)))
                    p_w = min(w, max(280, target_w, min_fade_w))

                # 防止窄长立绘为凑宽度而过度纵向放大导致头部下沉（最高允许 1.16× 轻度裁高）
                max_cover_w = max(int(round(nat_w * 1.16)), int(card_left) + 120)
                cover_w = min(p_w, max_cover_w)
                scale = max(p_h / sh, cover_w / sw)
                scaled_w = max(cover_w, int(round(sw * scale)))
                scaled_h = max(p_h, int(round(sh * scale)))
                scaled = src.resize((scaled_w, scaled_h), Image.Resampling.LANCZOS)

                # 人脸居中偏黄金右倾构图：完整保护面部/发冠，并尽量让人物肩袖延伸至 48%–60% 画布宽
                target_cx = card_left * 0.54
                safe_face_right = card_left * 0.90
                min_face_cx = card_left * 0.44
                max_face_cx = card_left * 0.62
                min_full_offset = float(p_w - scaled_w)

                desired_offset = min(0.0, target_cx - face_x * scaled_w)
                if detected and (face_right_x * scaled_w + desired_offset) > safe_face_right:
                    shift_for_right = safe_face_right - face_right_x * scaled_w
                    min_cx_offset = min_face_cx - face_x * scaled_w
                    desired_offset = min(desired_offset, max(min_cx_offset, shift_for_right))

                # 若略微向右放宽裁切仍完全保护面部，则尽量延展右缘宽度，提升大气包裹感
                min_target_out_w = min(scaled_w, p_w, int(round(w * (0.50 if is_compact else 0.49))))
                max_crop_for_width = max(0.0, float(scaled_w - min_target_out_w))
                if -desired_offset > max_crop_for_width:
                    relaxed_offset = -max_crop_for_width
                    cx_relaxed = face_x * scaled_w + relaxed_offset
                    right_relaxed = face_right_x * scaled_w + relaxed_offset
                    if (not detected) or (cx_relaxed <= max_face_cx and right_relaxed <= safe_face_right + 18.0):
                        desired_offset = relaxed_offset

                if desired_offset >= min_full_offset:
                    offset_x = desired_offset
                else:
                    cx_at_full = face_x * scaled_w + min_full_offset
                    right_at_full = face_right_x * scaled_w + min_full_offset
                    if (not detected) or (cx_at_full <= max_face_cx and right_at_full <= safe_face_right):
                        offset_x = min_full_offset
                    else:
                        offset_x = desired_offset

                crop_left = max(0, min(max(0, scaled_w - 1), int(round(-offset_x))))
                out_w = max(1, min(p_w, scaled_w - crop_left))

                if scaled_h > p_h:
                    if detected and face_top_y > 0.44:
                        crop_top = int(round(max(0.0, min(float(scaled_h - p_h), (face_top_y - 0.38) * scaled_h))))
                    else:
                        crop_top = 0
                else:
                    crop_top = 0
                p_fit = scaled.crop((crop_left, crop_top, crop_left + out_w, crop_top + p_h))

                face_right_out = face_right_x * scaled_w - crop_left
                if right_fade_ratio is not None:
                    eff_right_fade = max(0.0, min(0.75, float(right_fade_ratio)))
                else:
                    fade_start_x = min(
                        out_w * 0.66,
                        max(out_w * 0.44, (face_right_out + 12.0) if detected else (card_left * 0.76)),
                    )
                    eff_right_fade = max(0.34, min(0.56, (out_w - fade_start_x) / max(1, out_w)))

                reaches_bottom = (p_h + y_off) >= (h - 2)
                need_bottom_fade = bool(bottom_fade) if bottom_fade is not None else (not reaches_bottom)
                if need_bottom_fade:
                    eff_bottom_fade = max(float(portrait_bottom_fade), 0.32 if reaches_bottom else 0.42)
                    bottom_end_alpha = 0.0
                else:
                    eff_bottom_fade = 0.0
                    bottom_end_alpha = 1.0

                p_faded = _apply_left_portrait_fade(
                    p_fit,
                    peak_alpha=max(0.0, min(1.0, float(peak_alpha))),
                    right_fade_ratio=eff_right_fade,
                    top_fade_ratio=max(0.0, min(0.45, float(top_fade_ratio))),
                    bottom_fade_ratio=eff_bottom_fade,
                    bottom_end_alpha=bottom_end_alpha,
                    smoother=True,
                )
                canvas.alpha_composite(p_faded, (0, y_off))
            else:
                # 1. 左侧无框玩家角色名片（mode="column"，严格保持 /属性 原逻辑一字不改）
                y_off = max(0, min(h - 1, int(top_offset)))
                avail_h = max(1, h - y_off)
                if hero_height is not None:
                    p_h = max(120, min(avail_h, int(hero_height)))
                else:
                    p_h = min(avail_h, 960)

                if portrait_width is not None:
                    p_w = max(160, min(w, int(portrait_width)))
                else:
                    p_w = max(440, card_left + 44)

                scale = max(p_h / sh, p_w / sw)
                scaled_w = max(p_w, int(round(sw * scale)))
                scaled_h = max(p_h, int(round(sh * scale)))
                scaled = src.resize((scaled_w, scaled_h), Image.Resampling.LANCZOS)

                subject = _estimate_portrait_subject_x(src)
                detected = bool(subject["detected"])
                face_x = float(subject["face_x"])
                face_right_x = float(subject["face_right_x"])

                # 默认让脸部视觉重心对齐左侧可见区 [0..card_left] 中心，并保底左缘贴边不留空
                target_cx = card_left * 0.50
                min_full_offset = float(p_w - scaled_w)
                desired_offset = min(0.0, target_cx - face_x * scaled_w)

                if desired_offset >= min_full_offset:
                    offset_x = desired_offset
                else:
                    # 若仅按常规右边界贴齐 p_w，检查右偏脸是否仍会被渐隐带吃掉或被右侧卡片遮挡
                    right_at_full = face_right_x * scaled_w + min_full_offset
                    cx_at_full = face_x * scaled_w + min_full_offset
                    safe_face_right = card_left - 85.0
                    safe_face_cx = card_left * 0.60
                    min_allowed_end = max(440.0, card_left - 75.0)
                    if detected and (right_at_full > safe_face_right or cx_at_full > safe_face_cx):
                        offset_for_right = safe_face_right - face_right_x * scaled_w
                        offset_for_cx = safe_face_cx - face_x * scaled_w
                        offset_x = min(min_full_offset, offset_for_right, offset_for_cx)
                        offset_x = max(min_allowed_end - scaled_w, offset_x)
                    else:
                        offset_x = min_full_offset

                crop_left = max(0, int(round(-offset_x)))
                out_w = max(1, min(p_w, scaled_w - crop_left))
                crop_top = max(0, min(scaled_h - p_h, int(round((scaled_h - p_h) * 0.16))))
                p_fit = scaled.crop((crop_left, crop_top, crop_left + out_w, crop_top + p_h))

                face_right_out = face_right_x * scaled_w - crop_left
                if right_fade_ratio is not None:
                    eff_right_fade = max(0.0, min(0.75, float(right_fade_ratio)))
                elif out_w >= p_w:
                    eff_right_fade = 0.20
                else:
                    fade_px = max(58.0, min(96.0, (out_w - face_right_out) + 12.0))
                    eff_right_fade = min(0.28, fade_px / max(1, out_w))

                if bottom_fade is True:
                    eff_bottom_fade = max(portrait_bottom_fade, 0.34)
                    bottom_end_alpha = 0.0
                else:
                    eff_bottom_fade = max(portrait_bottom_fade, 0.28) if (p_h + y_off) < h else portrait_bottom_fade
                    bottom_end_alpha = 0.0 if (p_h + y_off) < h else 0.10

                p_faded = _apply_left_portrait_fade(
                    p_fit,
                    peak_alpha=max(0.0, min(1.0, float(peak_alpha))),
                    right_fade_ratio=eff_right_fade,
                    top_fade_ratio=max(0.0, min(0.45, float(top_fade_ratio))),
                    bottom_fade_ratio=eff_bottom_fade,
                    bottom_end_alpha=bottom_end_alpha,
                    smoother=(bottom_fade is True),
                )
                canvas.alpha_composite(p_faded, (0, y_off))



def encode_image_to_base64(
    image: Image.Image,
    *,
    quality: int = 95,
    format: str = "JPEG",
    crisp_text: bool = False,
    max_png_bytes: int = 2_800_000,
) -> str:
    """防 QQ 糊字的高清图像编码助手：常规卡片 JPEG q=95 + subsampling=0；高密小字长卡可传 crisp_text=True 优先无损 PNG。"""
    output = BytesIO()
    fmt = str(format or "JPEG").strip().upper()
    if fmt == "PNG":
        image.save(output, format="PNG", optimize=True, compress_level=6)
        return base64.b64encode(output.getvalue()).decode("utf-8")
    if crisp_text:
        png_buf = BytesIO()
        image.convert("RGB").save(png_buf, format="PNG", optimize=True, compress_level=6)
        png_bytes = png_buf.getvalue()
        if len(png_bytes) <= max(256_000, int(max_png_bytes)):
            return base64.b64encode(png_bytes).decode("utf-8")
    q = max(int(quality), 95) if int(quality) >= 90 else max(60, int(quality))
    image.convert("RGB").save(output, format="JPEG", quality=q, subsampling=0, optimize=True)
    return base64.b64encode(output.getvalue()).decode("utf-8")
