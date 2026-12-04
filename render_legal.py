#!/usr/bin/env python3
"""Render the multilingual legal pages from translated Markdown.

Each language directory holds privacy.md / terms.md / support.md / ui.json.
Chinese source comes from the AppStore folder in the app repo.
"""
import json
import os
import re
import sys

import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
APPSTORE = os.environ.get("SHUSHU_APPSTORE", "/Users/grp/Downloads/zcode/GS/CicadaLearn/AppStore")

LANGS = [
    ("zh", "中文", False),
    ("en", "English", False),
    ("ja", "日本語", False),
    ("ko", "한국어", False),
    ("es", "Español", False),
    ("fr", "Français", False),
    ("de", "Deutsch", False),
    ("pt", "Português", False),
    ("ru", "Русский", False),
    ("ar", "العربية", True),
    ("hi", "हिन्दी", False),
    ("it", "Italiano", False),
]
PAGES = ["privacy", "terms", "support"]

NAV = {
    "zh": {"privacy": "隐私", "terms": "条款", "support": "支持"},
    "en": {"privacy": "Privacy", "terms": "Terms", "support": "Support"},
    "ja": {"privacy": "プライバシー", "terms": "利用規約", "support": "サポート"},
    "ko": {"privacy": "개인정보", "terms": "이용약관", "support": "지원"},
    "es": {"privacy": "Privacidad", "terms": "Términos", "support": "Soporte"},
    "fr": {"privacy": "Confidentialité", "terms": "Conditions", "support": "Assistance"},
    "de": {"privacy": "Datenschutz", "terms": "Bedingungen", "support": "Support"},
    "pt": {"privacy": "Privacidade", "terms": "Termos", "support": "Suporte"},
    "ru": {"privacy": "Конфиденциальность", "terms": "Условия", "support": "Поддержка"},
    "ar": {"privacy": "الخصوصية", "terms": "الشروط", "support": "الدعم"},
    "hi": {"privacy": "गोपनीयता", "terms": "शर्तें", "support": "सहायता"},
    "it": {"privacy": "Privacy", "terms": "Termini", "support": "Supporto"},
}

DEFAULT_DISCLAIMER = {
    "zh": "如其他语言译本与中文版有冲突，以中文版为准。",
    "en": "This is a convenience translation. If there is any conflict, the Chinese version prevails.",
}

TEMPLATE = """<!DOCTYPE html>
<html lang="{code}"{dir}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{title} · 熟塾 Shushu</title>
<link rel="stylesheet" href="../style.css">
</head>
<body>
<nav><div class="inner">
  <a class="brand" href="../index.html">熟塾 · Shushu</a>
  <a href="./privacy.html"{on_privacy}>{nav_privacy}</a>
  <a href="./terms.html"{on_terms}>{nav_terms}</a>
  <a href="./support.html"{on_support}>{nav_support}</a>
  <select class="lang" aria-label="Language" onchange="location.href=this.value">
{options}
  </select>
</div></nav>
<main>
{content}
</main>
<footer>
  <p>{disclaimer}</p>
  <p>Contact: <a href="mailto:support@evokeself.com">support@evokeself.com</a> · © 2026 熟塾 Shushu</p>
</footer>
</body>
</html>
"""


def clean_zh(text: str) -> str:
    text = text.replace("- 地址：【待填经营地址】", "- 地址：以营业执照登记地址为准")
    text = text.replace("【主体名称以营业执照为准】", "（主体名称以营业执照为准）")
    text = text.replace("- 中国区备案号：【ICP 备案号待填】", "- 中国区 ICP 备案号：办理中")
    text = text.replace("- ICP 备案号：【待填】", "- ICP 备案号：办理中")
    text = text.replace("- App 备案号：【待填】", "- App 备案号：办理中")
    text = text.replace("【北京仲裁委员会 / 被告住所地人民法院】", "北京仲裁委员会")
    return text


def load_ui(code: str) -> dict:
    if code == "zh":
        return {
            "lang_name": "中文",
            "privacy": "隐私",
            "terms": "条款",
            "support": "支持",
            "disclaimer": DEFAULT_DISCLAIMER["zh"],
            "title_privacy": "隐私政策",
            "title_terms": "用户协议",
            "title_support": "支持与帮助",
        }
    path = os.path.join(ROOT, code, "ui.json")
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def read_page(code: str, page: str) -> str:
    if code == "zh":
        src = {"privacy": "privacy-zh.md", "terms": "terms-zh.md", "support": "support-zh.md"}[page]
        with open(os.path.join(APPSTORE, src), encoding="utf-8") as f:
            return clean_zh(f.read())
    with open(os.path.join(ROOT, code, f"{page}.md"), encoding="utf-8") as f:
        return f.read()


def render_page(code: str, page: str, ui: dict) -> str:
    md_text = read_page(code, page)
    body = markdown.markdown(md_text, extensions=["tables", "sane_lists"])
    title_key = f"title_{page}"
    title = ui.get(title_key) or ui.get(page) or page
    options = []
    for other, name, _ in LANGS:
        selected = " selected" if other == code else ""
        options.append(
            f'    <option value="../{other}/{page}.html"{selected}>{name}</option>'
        )
    return TEMPLATE.format(
        code=code,
        dir=' dir="rtl"' if code == "ar" else "",
        title=title,
        nav_privacy=NAV[code]["privacy"],
        nav_terms=NAV[code]["terms"],
        nav_support=NAV[code]["support"],
        on_privacy=' class="on"' if page == "privacy" else "",
        on_terms=' class="on"' if page == "terms" else "",
        on_support=' class="on"' if page == "support" else "",
        options="\n".join(options),
        content=body,
        disclaimer=ui.get("disclaimer") or DEFAULT_DISCLAIMER["en"],
    )


def render_index() -> str:
    cards = []
    for code, name, _ in LANGS:
        ui = load_ui(code)
        cards.append(
            f'<a class="card" href="./{code}/privacy.html"><b>{name}</b>'
            f'<span>{ui.get("title_privacy", "Privacy")} · {ui.get("title_terms", "Terms")} · {ui.get("title_support", "Support")}</span></a>'
        )
    return f"""<!DOCTYPE html>
<html lang="zh">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>熟塾 Shushu · Legal &amp; Support</title>
<link rel="stylesheet" href="./style.css">
</head>
<body>
<main style="padding-top:60px">
<h1>熟塾 · Shushu</h1>
<p class="meta">Legal &amp; Support · 多语言法律与支持页面</p>
<p>请选择语言 / Choose your language:</p>
{''.join(cards)}
<h2>Contact</h2>
<p><a href="mailto:support@evokeself.com">support@evokeself.com</a></p>
</main>
<footer>© 2026 熟塾 Shushu</footer>
</body>
</html>
"""


def main() -> int:
    only = sys.argv[1:] or [c for c, _, _ in LANGS]
    missing = []
    for code in only:
        out_dir = os.path.join(ROOT, code)
        os.makedirs(out_dir, exist_ok=True)
        for page in PAGES:
            try:
                html = render_page(code, page, load_ui(code))
            except FileNotFoundError:
                missing.append(f"{code}/{page}.md")
                continue
            with open(os.path.join(out_dir, f"{page}.html"), "w", encoding="utf-8") as f:
                f.write(html)
        print(f"rendered {code}")
    if missing:
        print("MISSING:", ", ".join(missing))
    if set(only) == {c for c, _, _ in LANGS}:
        with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
            f.write(render_index())
        print("rendered index.html")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
