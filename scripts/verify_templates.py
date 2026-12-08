#!/usr/bin/env python3
"""独立验证脚本：校验 24 套三端对齐、WCAG >= 4.5:1 对比度、HTML 模板变量与类名、文档链接及双模嵌合渲染。

推荐运行方式（避免产生 __pycache__）：
    python3 -B scripts/verify_templates.py
"""
from __future__ import annotations

import ast
import base64
import json
import re
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path

from PIL import Image, ImageDraw

SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = SKILL_ROOT / "templates"
sys.path.insert(0, str(TEMPLATES_DIR))

import sect_themes  # noqa: E402

VOID_HTML_TAGS = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}


class _TagBalanceParser(HTMLParser):
    """Lightweight HTML tag balance checker for standalone templates."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.stack: list[tuple[str, int]] = []
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t not in VOID_HTML_TAGS:
            self.stack.append((t, self.getpos()[0]))

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        return

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in VOID_HTML_TAGS:
            return
        if not self.stack:
            self.errors.append(f"Unexpected closing tag </{t}> at line {self.getpos()[0]}")
            return
        top, line = self.stack[-1]
        if top != t:
            self.errors.append(
                f"Mismatched closing tag </{t}> at line {self.getpos()[0]} (expected </{top}> opened at line {line})"
            )
        else:
            self.stack.pop()


def _parse_css_color(value: str) -> tuple[float, float, float, float]:
    val = value.strip()
    if val.startswith("#"):
        h = val[1:]
        if len(h) == 3:
            h = "".join(ch * 2 for ch in h)
        if len(h) != 6:
            raise ValueError(f"Unsupported hex color: {val}")
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0)
    m = re.match(
        r"rgba?\(\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*(?:,\s*([0-9.]+)\s*)?\)",
        val,
    )
    if m:
        return (
            float(m.group(1)),
            float(m.group(2)),
            float(m.group(3)),
            float(m.group(4)) if m.group(4) is not None else 1.0,
        )
    raise ValueError(f"Unsupported CSS color: {val}")


def _alpha_over(
    fg: tuple[float, float, float, float],
    bg: tuple[float, float, float, float],
) -> tuple[float, float, float, float]:
    a = fg[3]
    return (
        fg[0] * a + bg[0] * (1.0 - a),
        fg[1] * a + bg[1] * (1.0 - a),
        fg[2] * a + bg[2] * (1.0 - a),
        1.0,
    )


def _relative_luminance(rgb: tuple[float, float, float, float]) -> float:
    def _lin(channel: float) -> float:
        s = max(0.0, min(255.0, channel)) / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    return 0.2126 * _lin(rgb[0]) + 0.7152 * _lin(rgb[1]) + 0.0722 * _lin(rgb[2])


def _contrast_ratio(
    c1: tuple[float, float, float, float],
    c2: tuple[float, float, float, float],
) -> float:
    l1, l2 = _relative_luminance(c1), _relative_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _make_synthetic_portrait(size: tuple[int, int] = (600, 800)) -> Image.Image:
    """生成带模拟肤色人脸与渐变背景的测试立绘，用于零网络验证人脸重心与双向渐隐。"""
    w, h = size
    im = Image.new("RGBA", (w, h), (36, 48, 72, 255))
    draw = ImageDraw.Draw(im)
    draw.ellipse((150, 40, 450, 390), fill=(26, 22, 34, 255))
    draw.ellipse((210, 120, 390, 330), fill=(238, 206, 194, 255))
    draw.polygon([(110, 360), (490, 360), (540, 790), (60, 790)], fill=(196, 174, 212, 255))
    return im


def verify_sect_themes_module() -> tuple[list[str], Path]:
    py_path = TEMPLATES_DIR / "sect_themes.py"
    source = py_path.read_text(encoding="utf-8")

    # 零 app. 导入检查（AST 级别）
    tree = ast.parse(source, filename=str(py_path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert not (alias.name == "app" or alias.name.startswith("app.")), (
                    f"Forbidden app import in sect_themes.py: {alias.name}"
                )
        elif isinstance(node, ast.ImportFrom):
            mod = node.module or ""
            assert not (mod == "app" or mod.startswith("app.")), (
                f"Forbidden app from-import in sect_themes.py: {mod}"
            )

    assert len(sect_themes.SECT_UI_PROFILES) == 22, f"Expected 22 sects, got {len(sect_themes.SECT_UI_PROFILES)}"
    assert len(sect_themes.KUNGFU_UI_PROFILES) == 2, (
        f"Expected 2 kungfu profiles, got {len(sect_themes.KUNGFU_UI_PROFILES)}"
    )
    assert len(sect_themes.SCHOOL_ICON_URL_MAP) == 22, (
        f"Expected 22 school icons, got {len(sect_themes.SCHOOL_ICON_URL_MAP)}"
    )
    assert len(sect_themes.KUNGFU_ICON_URL_MAP) == 33, (
        f"Expected 33 kungfu icons, got {len(sect_themes.KUNGFU_ICON_URL_MAP)}"
    )

    # 别名、心法与图标解析
    assert sect_themes.resolve_sect_ui_profile("气纯")["label"] == sect_themes.KUNGFU_UI_PROFILES["紫霞功"]["label"]
    assert sect_themes.resolve_sect_ui_profile("太虚剑意")["label"] == sect_themes.KUNGFU_UI_PROFILES["太虚剑意"]["label"]
    assert sect_themes.resolve_sect_ui_profile("七秀")["mode"] == "light"
    assert sect_themes.resolve_sect_ui_profile("万花")["mode"] == "dark"
    assert sect_themes.resolve_sect_ui_profile("刀宗")["mode"] == "dark"
    assert sect_themes.resolve_sect_ui_profile("未知门派")["school"] == "大侠"

    assert sect_themes.resolve_sect_icon_url("紫霞功") == "https://img.jx3box.com/image/xf/10014.png"
    assert sect_themes.resolve_school_icon_url("紫霞功") == "https://img.jx3box.com/image/force/4.png"
    assert sect_themes.resolve_sect_icon_url("刀宗") == "https://img.jx3box.com/image/force/213.png"
    assert sect_themes.resolve_sect_icon_url("无相楼") == "https://img.jx3box.com/image/school/39.png"

    # 动态对比度工具
    assert sect_themes.contrast_text_for_rgb((250, 240, 180)) == "#111827"
    assert sect_themes.contrast_text_for_rgb((24, 30, 56)) == "#FFFFFF"

    # 人脸重心检测与双模嵌合渲染
    portrait = _make_synthetic_portrait()
    subject = sect_themes._estimate_portrait_subject_x(portrait)
    assert subject["detected"] is True, f"Face detection failed: {subject}"
    assert 0.38 <= subject["face_x"] <= 0.62, f"Unexpected face_x: {subject}"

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

    all_keys = list(sect_themes.SECT_UI_PROFILES) + list(sect_themes.KUNGFU_UI_PROFILES)
    return all_keys, out_dir


def verify_tokens_icons_and_wcag(all_keys: list[str]) -> tuple[dict, str, set[str], set[str], dict[str, float]]:
    css_text = (TEMPLATES_DIR / "liquid-glass-tokens.css").read_text(encoding="utf-8")
    icons_data = json.loads((TEMPLATES_DIR / "sect-icons.json").read_text(encoding="utf-8"))

    # 1. sect-icons.json 结构与三端 24 套 100% 对齐
    assert icons_data["counts"] == {"sects": 22, "kungfus": 33, "profiles": 24}, (
        f"Unexpected counts in sect-icons.json: {icons_data['counts']}"
    )
    assert set(icons_data["sects"].keys()) == set(sect_themes.SECT_UI_PROFILES.keys()), (
        "sects keys mismatch between sect-icons.json and sect_themes.py"
    )
    assert set(icons_data["kungfus"].keys()) == set(sect_themes.KUNGFU_ICON_URL_MAP.keys()), (
        "kungfus keys mismatch between sect-icons.json and sect_themes.py"
    )
    assert set(icons_data["profiles"].keys()) == set(all_keys), (
        "24 profile keys mismatch between sect-icons.json and sect_themes.py"
    )

    for school, entry in icons_data["sects"].items():
        assert entry["icon_url"] == sect_themes.SCHOOL_ICON_URL_MAP[school], (
            f"School icon mismatch for {school}"
        )
    for kungfu, entry in icons_data["kungfus"].items():
        assert entry["icon_url"] == sect_themes.KUNGFU_ICON_URL_MAP[kungfu], (
            f"Kungfu icon mismatch for {kungfu}"
        )

    # 2. CSS 24 套块对齐 + WCAG >= 4.5:1 + 通透度 alpha 检查
    blocks = dict(re.findall(r'\[data-sect="([^"]+)"\]\s*\{([^}]+)\}', css_text))
    assert set(blocks.keys()) == set(all_keys), (
        f"CSS [data-sect] mismatch: missing={set(all_keys) - set(blocks)}, extra={set(blocks) - set(all_keys)}"
    )

    # 刀宗对角双蓝底图检查
    assert "linear-gradient(135deg, #8ED0F6" in blocks["刀宗"], (
        "Missing 刀宗 135deg dual-blue diagonal gradient in liquid-glass-tokens.css"
    )

    min_panel_cr = 999.0
    min_subpanel_cr = 999.0
    min_pill_panel_cr = 999.0
    min_pill_bg_cr = 999.0

    for key in all_keys:
        body = blocks[key]
        vars_map = {k.strip(): v.strip() for k, v in re.findall(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;]+);", body)}
        mode = vars_map["--sect-mode"]
        py_prof = (
            sect_themes.SECT_UI_PROFILES[key]
            if key in sect_themes.SECT_UI_PROFILES
            else sect_themes.KUNGFU_UI_PROFILES[key]
        )
        json_prof = icons_data["profiles"][key]
        assert mode == py_prof["mode"] == json_prof["mode"], f"Mode mismatch for {key}"

        panel_fill = _parse_css_color(vars_map["--sect-panel-fill"])
        subpanel_fill = _parse_css_color(vars_map["--sect-subpanel-fill"])
        pill_bg = _parse_css_color(vars_map["--sect-pill-bg"])
        pill_text = _parse_css_color(vars_map["--sect-pill-text"])
        text_primary = _parse_css_color(vars_map["--sect-text-primary"])

        # 通透度红线检查（防止退化回实心白板）
        if mode == "light":
            assert 0.36 <= panel_fill[3] <= 0.54, (
                f"Light panel alpha out of Liquid Glass range for {key}: {panel_fill[3]}"
            )
            assert 0.56 <= subpanel_fill[3] <= 0.76, (
                f"Light subpanel alpha out of range for {key}: {subpanel_fill[3]}"
            )
        else:
            assert 0.38 <= panel_fill[3] <= 0.56, (
                f"Dark panel alpha out of Liquid Glass range for {key}: {panel_fill[3]}"
            )

        bg_stops = [
            _parse_css_color(vars_map["--sect-bg-top"]),
            _parse_css_color(vars_map["--sect-bg-mid"]),
            _parse_css_color(vars_map["--sect-bg-bottom"]),
        ]
        for idx, bg in enumerate(bg_stops):
            panel_comp = _alpha_over(panel_fill, bg)
            subpanel_comp = _alpha_over(subpanel_fill, panel_comp)
            pill_on_panel = _alpha_over(pill_bg, panel_comp)
            pill_on_bg = _alpha_over(pill_bg, bg)

            c_panel = _contrast_ratio(text_primary, panel_comp)
            c_sub = _contrast_ratio(text_primary, subpanel_comp)
            c_pill_panel = _contrast_ratio(pill_text, pill_on_panel)
            c_pill_bg = _contrast_ratio(pill_text, pill_on_bg)

            assert c_panel >= 4.5, f"WCAG FAIL {key}[bg{idx}] text_primary on panel: {c_panel:.2f}:1"
            assert c_sub >= 4.5, f"WCAG FAIL {key}[bg{idx}] text_primary on subpanel: {c_sub:.2f}:1"
            assert c_pill_panel >= 4.5, f"WCAG FAIL {key}[bg{idx}] pill_text on pill(panel): {c_pill_panel:.2f}:1"
            assert c_pill_bg >= 4.5, f"WCAG FAIL {key}[bg{idx}] pill_text on pill(bg): {c_pill_bg:.2f}:1"

            min_panel_cr = min(min_panel_cr, c_panel)
            min_subpanel_cr = min(min_subpanel_cr, c_sub)
            min_pill_panel_cr = min(min_pill_panel_cr, c_pill_panel)
            min_pill_bg_cr = min(min_pill_bg_cr, c_pill_bg)

    defined_css_vars = set(re.findall(r"(--[a-zA-Z0-9_-]+)\s*:", css_text))
    defined_jx3_classes = set(re.findall(r"\.(jx3-[a-zA-Z0-9_-]+)", css_text))

    wcag_stats = {
        "min_panel": min_panel_cr,
        "min_subpanel": min_subpanel_cr,
        "min_pill_panel": min_pill_panel_cr,
        "min_pill_bg": min_pill_bg_cr,
    }
    return icons_data, css_text, defined_css_vars, defined_jx3_classes, wcag_stats


def verify_html_templates(
    all_keys: list[str],
    icons_data: dict,
    defined_css_vars: set[str],
    defined_jx3_classes: set[str],
) -> dict[str, dict[str, int]]:
    template_reqs = {
        "role-attribute-card.html": {
            "required_tokens": [
                'id="attrStage"',
                "jx3-attr-stage",
                "jx3-portrait-column",
                "jx3-attr-topbar",
                "jx3-attr-mid-col",
                "jx3-attr-right-col",
                "jx3-attr-bottom-span",
                "jx3-icon-well",
                "jx3-watermark-halo",
                "jx3-watermark-emblem",
            ],
            "forbidden_patterns": [
                r"text-overflow\s*:\s*ellipsis",
            ],
        },
        "role-card-demo.html": {
            "required_tokens": [
                'id="cardStage"',
                "jx3-card-stage",
                "jx3-portrait-ambient",
                "jx3-portrait-hero",
                "jx3-hero-header-grid",
                "jx3-icon-well",
                "jx3-watermark-halo",
                "jx3-watermark-emblem",
            ],
            "forbidden_patterns": [],
        },
        "dense-bento-card.html": {
            "required_tokens": [
                'id="bentoStage"',
                "jx3-card-stage",
                "jx3-bento-2col",
                "jx3-icon-well",
                "jx3-watermark-halo",
                "jx3-watermark-emblem",
            ],
            "forbidden_patterns": [],
        },
    }

    summary: dict[str, dict[str, int]] = {}
    for fname, spec in template_reqs.items():
        path = TEMPLATES_DIR / fname
        assert path.is_file(), f"Missing HTML template: {path}"
        html = path.read_text(encoding="utf-8")

        # 1. HTML 标签平衡校验（剔除 <script> 内模板字符串避免误报）
        html_no_script = re.sub(r"<script\b[^>]*>.*?</script>", "<script></script>", html, flags=re.S | re.I)
        parser = _TagBalanceParser()
        parser.feed(html_no_script)
        assert not parser.errors, f"HTML tag errors in {fname}: {parser.errors}"
        assert not parser.stack, f"Unclosed HTML tags in {fname}: {parser.stack}"

        # 2. CSS 变量引用全部有定义
        local_defined_vars = set(re.findall(r"(--[a-zA-Z0-9_-]+)\s*:", html))
        used_vars = set(re.findall(r"var\(\s*(--[a-zA-Z0-9_-]+)", html))
        missing_vars = used_vars - defined_css_vars - local_defined_vars
        assert not missing_vars, f"Undefined CSS variables in {fname}: {sorted(missing_vars)}"

        # 3. jx3-* 类名全部有定义
        used_jx3_classes = set(re.findall(r"\b(jx3-[a-zA-Z0-9_-]+)\b", html))
        # 剔除仅出现在纯文本标题里的说明字符串（如果全在 class="..." 里则必然是类名）
        class_attr_jx3: set[str] = set()
        for m in re.finditer(r'class="([^"]+)"', html):
            for tok in m.group(1).split():
                if tok.startswith("jx3-"):
                    class_attr_jx3.add(tok)
        missing_classes = class_attr_jx3 - defined_jx3_classes
        assert not missing_classes, f"Undefined jx3-* classes in {fname}: {sorted(missing_classes)}"

        # 4. 必备骨架结构与禁止反例检查
        for req in spec["required_tokens"]:
            assert req in html, f"Missing required structure {req!r} in {fname}"
        for pat in spec["forbidden_patterns"]:
            assert not re.search(pat, html, flags=re.I), f"Forbidden anti-pattern {pat!r} found in {fname}"

        # 5. 内置 FALLBACK_PROFILES 覆盖全部 24 套且图标 URL 与 sect-icons.json 一致
        fb_match = re.search(r"const\s+FALLBACK_PROFILES\s*=\s*\{(.*?)\n\s*\};", html, flags=re.S)
        assert fb_match, f"Missing FALLBACK_PROFILES in {fname}"
        fb_body = fb_match.group(1)
        fb_keys = re.findall(r'"([^"]+)"\s*:\s*\{', fb_body)
        assert set(fb_keys) == set(all_keys), (
            f"FALLBACK_PROFILES keys mismatch in {fname}: missing={set(all_keys) - set(fb_keys)}"
        )
        for key in all_keys:
            expected_school_icon = icons_data["profiles"][key]["school_icon_url"]
            assert expected_school_icon in fb_body, (
                f"Missing school_icon_url {expected_school_icon} for {key} in {fname}"
            )

        summary[fname] = {
            "css_vars": len(used_vars),
            "jx3_classes": len(class_attr_jx3),
            "fallback_profiles": len(fb_keys),
            "all_jx3_mentions": len(used_jx3_classes),
        }
    return summary


def verify_docs_and_hygiene() -> tuple[int, int]:
    skill_md = SKILL_ROOT / "SKILL.md"
    skill_lines = len(skill_md.read_text(encoding="utf-8").splitlines())
    assert skill_lines < 250, f"SKILL.md too long: {skill_lines} lines (limit < 250)"

    # Markdown 相对链接全量校验
    md_files = [skill_md, SKILL_ROOT / "README.md", *sorted((SKILL_ROOT / "references").glob("*.md"))]
    link_count = 0
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        # 剔除围栏代码块内的伪链接
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.S)
        for m in re.finditer(r"!?\[[^\]]*\]\(([^)]+)\)", text_no_code):
            target = m.group(1).strip().split("#", 1)[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md.parent / target).resolve()
            assert resolved.exists(), f"Broken relative link in {md.relative_to(SKILL_ROOT)}: {target}"
            link_count += 1

    # 仓库洁净度扫描（禁止缓存文件、本机绝对路径、IPv4、常见凭据字段）
    forbidden_patterns = [
        (re.compile(r"/Users/[A-Za-z0-9._-]+"), "macOS user home path"),
        (re.compile(r"/home/[A-Za-z0-9._-]+"), "Linux user home path"),
        (re.compile(r"[A-Za-z]:\\Users\\[A-Za-z0-9._-]+"), "Windows user home path"),
        (re.compile(r"(?:api[_-]?key|secret[_-]?key|access[_-]?token|ticket)\s*[:=]\s*['\"][^'\"]{8,}['\"]", re.I), "hardcoded credential"),
        (re.compile(r"\bBearer\s+[A-Za-z0-9._-]{16,}\b"), "bearer credential"),
        (re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"), "IPv4 address"),
    ]
    for path in sorted(SKILL_ROOT.rglob("*")):
        rel = path.relative_to(SKILL_ROOT)
        if path.is_dir():
            assert path.name != "__pycache__", f"Found __pycache__ directory: {rel}"
            continue
        assert path.suffix != ".pyc" and path.name != ".DS_Store", f"Found unwanted artifact file: {rel}"
        if path.suffix.lower() in {".jpg", ".jpeg", ".png", ".gif", ".webp"}:
            continue
        if path == Path(__file__).resolve():
            continue
        content = path.read_text(encoding="utf-8", errors="replace")
        for pat, desc in forbidden_patterns:
            hit = pat.search(content)
            assert hit is None, f"Hygiene violation ({desc}: {hit.group(0)!r}) in {rel}"

    return skill_lines, link_count


def main() -> int:
    all_keys, out_dir = verify_sect_themes_module()
    icons_data, _css_text, defined_css_vars, defined_jx3_classes, wcag_stats = verify_tokens_icons_and_wcag(all_keys)
    html_summary = verify_html_templates(all_keys, icons_data, defined_css_vars, defined_jx3_classes)
    skill_lines, link_count = verify_docs_and_hygiene()

    print(
        "OK: 24/24 profiles aligned (sect_themes.py + liquid-glass-tokens.css + sect-icons.json), "
        f"22 sects + 33 kungfus icons verified."
    )
    print(
        "OK: WCAG >= 4.5:1 passed for 24/24 sects across all 3 gradient stops "
        f"(min panel={wcag_stats['min_panel']:.2f}:1, "
        f"subpanel={wcag_stats['min_subpanel']:.2f}:1, "
        f"pill/panel={wcag_stats['min_pill_panel']:.2f}:1, "
        f"pill/bg={wcag_stats['min_pill_bg']:.2f}:1)."
    )
    for fname, info in html_summary.items():
        print(
            f"OK: {fname} balanced HTML, {info['css_vars']} CSS vars & {info['jx3_classes']} jx3-* classes verified, "
            f"{info['fallback_profiles']}/24 fallback profiles synced."
        )
    print(
        f"OK: SKILL.md={skill_lines} lines (<250), {link_count}/{link_count} relative markdown links valid, "
        f"zero __pycache__/secrets/local paths. Pillow demos in {out_dir}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
