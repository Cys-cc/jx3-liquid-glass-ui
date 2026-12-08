#!/usr/bin/env python3
"""独立验证脚本：校验 24 套门派色板完整度、动态对比度与双层全景名片嵌合渲染。"""
from __future__ import annotations

import base64
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw

SKILL_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_ROOT / "templates"))

import sect_themes  # noqa: E402


def _make_synthetic_portrait(size: tuple[int, int] = (600, 800)) -> Image.Image:
    """生成带模拟肤色人脸与渐变背景的测试立绘，用于零网络验证人脸重心与双向渐隐。"""
    w, h = size
    im = Image.new("RGBA", (w, h), (36, 48, 72, 255))
    draw = ImageDraw.Draw(im)
    # 模拟发冠与长发
    draw.ellipse((150, 40, 450, 390), fill=(26, 22, 34, 255))
    # 模拟人脸（落入 YCbCr/RGB 肤色区间）
    draw.ellipse((210, 120, 390, 330), fill=(238, 206, 194, 255))
    # 模拟衣襟与肩部
    draw.polygon([(110, 360), (490, 360), (540, 790), (60, 790)], fill=(196, 174, 212, 255))
    return im


def main() -> int:
    assert len(sect_themes.SECT_UI_PROFILES) == 22, f"Expected 22 sects, got {len(sect_themes.SECT_UI_PROFILES)}"
    assert len(sect_themes.KUNGFU_UI_PROFILES) == 2, f"Expected 2 kungfu profiles, got {len(sect_themes.KUNGFU_UI_PROFILES)}"

    # 验证别名与心法解析
    assert sect_themes.resolve_sect_ui_profile("气纯")["label"] == sect_themes.KUNGFU_UI_PROFILES["紫霞功"]["label"]
    assert sect_themes.resolve_sect_ui_profile("太虚剑意")["label"] == sect_themes.KUNGFU_UI_PROFILES["太虚剑意"]["label"]
    assert sect_themes.resolve_sect_ui_profile("七秀")["mode"] == "light"
    assert sect_themes.resolve_sect_ui_profile("万花")["mode"] == "dark"
    assert sect_themes.resolve_sect_ui_profile("未知门派")["school"] == "大侠"

    # 验证动态对比度工具
    assert sect_themes.contrast_text_for_rgb((250, 240, 180)) == "#111827"
    assert sect_themes.contrast_text_for_rgb((24, 30, 56)) == "#FFFFFF"

    # 验证人脸重心检测
    portrait = _make_synthetic_portrait()
    subject = sect_themes._estimate_portrait_subject_x(portrait)
    assert subject["detected"] is True, f"Face detection failed: {subject}"
    assert 0.38 <= subject["face_x"] <= 0.62, f"Unexpected face_x: {subject}"

    # 验证 Light Hero / Dark Tall Hero / Column 三种模式真实渲染与高清编码
    out_dir = Path(tempfile.mkdtemp(prefix="jx3_liquid_glass_verify_"))
    cases = [
        ("demo_hero_light.jpg", "七秀", (1440, 960), "hero", 468, False),
        ("demo_hero_dark_tall.jpg", "万花", (1200, 1680), "hero", 446, False),
        ("demo_column_attr.jpg", "刀宗", (1604, 1157), "column", 523, False),
        ("demo_crisp_png.png", "七秀", (1600, 1200), "hero", 468, True),
    ]
    for fname, sect, size, mode, card_left, crisp in cases:
        profile = sect_themes.resolve_sect_ui_profile(sect)
        canvas = sect_themes.build_sect_backdrop(size, profile)
        sect_themes.composite_role_portrait_blend(
            canvas,
            profile,
            card_left=card_left,
            left_portrait=portrait,
            mode=mode,
        )
        b64 = sect_themes.encode_image_to_base64(canvas, crisp_text=crisp)
        raw = base64.b64decode(b64)
        assert len(raw) > 5_000, f"Output too small for {fname}"
        (out_dir / fname).write_bytes(raw)

    # 校验 CSS Token 文件涵盖全部 24 套门派/心法
    css_text = (SKILL_ROOT / "templates" / "liquid-glass-tokens.css").read_text(encoding="utf-8")
    for key in list(sect_themes.SECT_UI_PROFILES) + list(sect_themes.KUNGFU_UI_PROFILES):
        assert f'[data-sect="{key}"]' in css_text, f"Missing CSS block for {key}"

    print(f"OK: 24 profiles, face framing, hero/column blends, CSS tokens & crisp encoding passed. Demos in {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
