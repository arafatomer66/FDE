"""Build the FDE website from the repo's markdown into docs/ (served by GitHub Pages).

    pip install -r site/requirements.txt
    python site/build.py

One source of truth: edit the .md files (English at the root, Bangla under bn/), rebuild, commit docs/.
"""

from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import unicodedata
from pathlib import Path

import markdown
from markdown.extensions.toc import slugify_unicode
from pygments.formatters import HtmlFormatter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs"
SITE = ROOT / "site"
REPO = "https://github.com/arafatomer66/FDE"
SITE_URL = "https://arafatomer66.github.io/FDE/"

# Sidebar and reading order: (section, [(source md, short label)]). Prev/next follows this order.
NAV = [
    ("Start", [
        ("ROADMAP.md", "Roadmap"),
        ("SKILLS-MATRIX.md", "Skills matrix"),
        ("PREREQUISITES.md", "Starting from zero"),
    ]),
    ("Role", [
        ("guide/00-what-is-an-fde.md", "00 · What an FDE is"),
        ("guide/01-mindset.md", "01 · Mindset"),
        ("guide/17-completing-a-project.md", "17 · Completing a project"),
        ("guide/13-customer-skills.md", "13 · Customer skills"),
    ]),
    ("Build", [
        ("guide/02-engineering-foundations.md", "02 · Engineering foundations"),
        ("guide/03-ai-capabilities-and-limits.md", "03 · Capabilities and limits"),
        ("guide/04-building-with-llm-apis.md", "04 · Building with LLM APIs"),
        ("guide/05-platform-decisions.md", "05 · Platform decisions"),
        ("guide/06-coding-agents-in-customer-repos.md", "06 · Coding agents"),
        ("guide/07-connecting-customer-systems.md", "07 · Customer systems"),
        ("guide/08-packaging-reuse.md", "08 · Packaging"),
        ("guide/09-evaluation.md", "09 · Evaluation"),
        ("guide/18-requirements-and-solution-architecture.md", "18 · Requirements and architecture"),
        ("guide/19-full-stack-delivery.md", "19 · Full stack delivery"),
        ("guide/26-frontend-and-auth.md", "26 · Frontend and auth"),
        ("guide/20-workflow-automation.md", "20 · Workflow automation"),
    ]),
    ("Deliver", [
        ("guide/10-delivery-methodology.md", "10 · Delivery methodology"),
        ("guide/15-engagement-playbook.md", "15 · Engagement playbook"),
        ("guide/11-adoption-and-scale.md", "11 · Adoption and scale"),
        ("guide/12-production-readiness.md", "12 · Production readiness"),
        ("guide/22-when-it-goes-wrong.md", "22 · When it goes wrong"),
        ("guide/23-security-procurement-legal.md", "23 · Security, procurement, legal"),
        ("guide/24-inside-your-own-company.md", "24 · Inside your own company"),
        ("guide/16-regulated-industries.md", "16 · Regulated industries"),
    ]),
    ("Career", [
        ("guide/14-getting-the-job.md", "14 · Getting the job"),
        ("guide/25-remote-and-freelance-routes.md", "25 · Remote and freelance routes"),
        ("guide/21-gtm-engineering.md", "21 · GTM engineering"),
        ("INTERVIEW.md", "Interview kit"),
    ]),
    ("Practice", [
        ("labs/README.md", "Labs"),
        ("case-study/README.md", "Worked case study"),
        ("case-study/documents.md", "Case study documents"),
        ("projects/README.md", "Portfolio projects"),
        ("REAL-WORLD.md", "Real world lessons"),
    ]),
    ("Reference", [
        ("templates/README.md", "Templates"),
        ("RESOURCES.md", "Resources"),
        ("GLOSSARY.md", "Glossary"),
    ]),
]
# Built as pages (and searchable) but not listed in the sidebar; they sit under this sidebar entry.
EXTRA_GLOBS = {"templates/*.md": "templates/README.md"}

LANGS = {
    "en": {
        "prefix": "", "other": "bn", "other_label": "বাংলা", "site": "FDE Field Guide",
        "desc": "The complete, practical guide to becoming a Forward Deployed Engineer.",
        "ui": {"search": "Search the guide", "search_ph": "Search modules, labs, templates…", "toc": "On this page",
               "edit": "Edit this page on GitHub", "prev": "Previous", "next": "Next", "brand": "Field Guide",
               "hint": "to move · ↵ to open · esc to close", "real": "Real cases", "done": "Checklist",
               "quiz": "Self check", "practice": "Hands on", "copy": "Copy", "copied": "Copied",
               "none": "No matches", "anchor": "Link to this section", "count": "results", "skip": "Skip to content", "menu": "Open navigation",
               "theme": "Switch light or dark theme", "searchlabel": "Search", "of": "of"},
        "labels": {},
    },
    "bn": {
        "prefix": "bn/", "other": "en", "other_label": "English", "site": "FDE ফিল্ড গাইড",
        "desc": "Forward Deployed Engineer হওয়ার পুরো গাইড, হাতে কলমে, বাংলায়।",
        "ui": {"search": "খুঁজে দেখো", "search_ph": "মডিউল, ল্যাব, টেমপ্লেট খোঁজো…", "toc": "এই পেজে",
               "edit": "ভুল পেলে GitHub এ ঠিক করে দাও", "prev": "আগের", "next": "পরের", "brand": "ফিল্ড গাইড",
               "hint": "দিয়ে ওঠানামা · ↵ খুলতে · esc বন্ধ করতে", "real": "সত্যি ঘটনা", "done": "চেকলিস্ট",
               "quiz": "নিজেকে যাচাই", "practice": "হাতে কলমে", "copy": "কপি", "copied": "কপি হয়েছে",
               "none": "কিছু পাওয়া যায়নি", "anchor": "এই অংশের লিংক", "count": "টা ফলাফল", "skip": "সরাসরি লেখায় যাও", "menu": "মেনু খোলো",
               "theme": "লাইট বা ডার্ক থিম বদলাও", "searchlabel": "খোঁজো", "of": "এর মধ্যে"},
        "labels": {
            "Start": "শুরু", "Role": "রোল", "Build": "বিল্ড", "Deliver": "ডেলিভারি", "Career": "ক্যারিয়ার",
            "Practice": "প্র্যাকটিস", "Reference": "রেফারেন্স",
            "Roadmap": "রোডম্যাপ", "Skills matrix": "স্কিলস ম্যাট্রিক্স",
            "Starting from zero": "একদম শূন্য থেকে শুরু",
            "00 · What an FDE is": "00 · FDE কী", "01 · Mindset": "01 · মাইন্ডসেট",
            "17 · Completing a project": "17 · প্রজেক্ট শেষ করা", "13 · Customer skills": "13 · কাস্টমার স্কিল",
            "24 · Inside your own company": "24 · নিজের কোম্পানির ভেতরে",
            "02 · Engineering foundations": "02 · ইঞ্জিনিয়ারিং ভিত্তি",
            "03 · Capabilities and limits": "03 · AI কী পারে, কী পারে না",
            "04 · Building with LLM APIs": "04 · LLM API দিয়ে বিল্ড", "05 · Platform decisions": "05 · প্ল্যাটফর্ম সিদ্ধান্ত",
            "06 · Coding agents": "06 · Coding agent", "07 · Customer systems": "07 · কাস্টমারের সিস্টেম",
            "08 · Packaging": "08 · প্যাকেজিং", "09 · Evaluation": "09 · Evaluation",
            "18 · Requirements and architecture": "18 · Requirements ও architecture",
            "19 · Full stack delivery": "19 · Full stack ডেলিভারি", "26 · Frontend and auth": "26 · Frontend আর auth", "20 · Workflow automation": "20 · Workflow automation",
            "10 · Delivery methodology": "10 · ডেলিভারি পদ্ধতি", "15 · Engagement playbook": "15 · Engagement playbook",
            "11 · Adoption and scale": "11 · Adoption ও scale", "12 · Production readiness": "12 · Production প্রস্তুতি",
            "22 · When it goes wrong": "22 · যখন ঝামেলা বাধে",
            "23 · Security, procurement, legal": "23 · Security, procurement, legal",
            "16 · Regulated industries": "16 · Regulated ইন্ডাস্ট্রি",
            "14 · Getting the job": "14 · চাকরি পাওয়া",
            "25 · Remote and freelance routes": "25 · রিমোট আর ফ্রিল্যান্স পথ",
            "21 · GTM engineering": "21 · GTM engineering", "Interview kit": "ইন্টারভিউ কিট",
            "Labs": "ল্যাব", "Worked case study": "আগাগোড়া একটা কেস স্টাডি",
            "Case study documents": "কেস স্টাডির সব ডকুমেন্ট", "Portfolio projects": "পোর্টফোলিও প্রজেক্ট",
            "Real world lessons": "সত্যি ঘটনা থেকে শিক্ষা", "Templates": "টেমপ্লেট",
            "Resources": "রিসোর্স", "Glossary": "শব্দকোষ",
        },
    },
}
BN_FONTS = '<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600&family=Noto+Serif+Bengali:wght@500;600;700&display=swap" rel="stylesheet">'


def out_path(src: str) -> str:
    """Repo relative .md path -> site relative .html path."""
    p = Path(src)
    if p.name == "README.md":
        return str(p.parent / "index.html") if str(p.parent) != "." else "index.html"
    return str(p.with_suffix(".html")).lower()


def nav_sources() -> list[str]:
    return [src for _, items in NAV for src, _ in items]


def extra_sources() -> dict[str, str]:
    """English source -> the nav entry it sits under."""
    listed, out = set(nav_sources()), {}
    for pattern, parent in EXTRA_GLOBS.items():
        for p in sorted(ROOT.glob(pattern)):
            rel_p = str(p.relative_to(ROOT))
            if rel_p not in listed:
                out[rel_p] = parent
    return out


def rel(from_out: str, to_out: str) -> str:
    return "../" * from_out.count("/") + to_out


def tr(lang: str, text: str) -> str:
    return LANGS[lang]["labels"].get(text, text)


def fix_lists(md_text: str) -> str:
    """Python-Markdown needs a blank line before a list; GitHub doesn't. Add one."""
    out, prev, in_code = [], "", False
    for line in md_text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        is_item = bool(re.match(r"^\s*([-*+]|\d+\.)\s", line))
        prev_item = bool(re.match(r"^\s*([-*+]|\d+\.)\s", prev))
        if not in_code and is_item and prev.strip() and not prev_item and not prev.startswith(("#", "|", ">")):
            out.append("")
        out.append(line)
        prev = line
    return "\n".join(out) + "\n"


def convert(md_text: str, unicode_ids: bool = False):
    toc_cfg = {"toc_depth": "2-3", "permalink": "#", "permalink_class": "anchor"}
    if unicode_ids:
        toc_cfg["slugify"] = slugify_unicode
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "codehilite", "toc", "sane_lists", "attr_list", "md_in_html"],
        extension_configs={"codehilite": {"guess_lang": False, "css_class": "codehilite"}, "toc": toc_cfg},
    )
    body = md.convert(fix_lists(md_text))
    return body, (md.toc if md.toc_tokens else "")


def heading_ids(body: str) -> list[str]:
    return re.findall(r'<h[1-6] id="([^"]*)"', body)


def rewrite_links(body: str, src: str, page_out: str, known: set[str]) -> str:
    src_dir = Path(src).parent

    def fix(m: re.Match) -> str:
        attr, url = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|#|data:)", url):
            return m.group(0)
        path, _, anchor = url.partition("#")
        try:
            target = (ROOT / src_dir / path).resolve().relative_to(ROOT) if path else Path(src)
        except ValueError:
            return m.group(0)
        t = str(target)
        if (ROOT / t).is_dir():
            readme = f"{t}/README.md" if t != "." else "README.md"
            new = rel(page_out, out_path(readme)) if readme in known else f"{REPO}/tree/main/{t}"
        elif t.endswith(".md") and (t in known or t in ("README.md", "bn/README.md")):
            new = rel(page_out, out_path(t))
        else:
            new = f"{REPO}/blob/main/{t}"
        if anchor:
            new += "#" + anchor
        return f'{attr}="{new}"'

    return re.sub(r'(href|src)="([^"]+)"', fix, body)


def checkboxes(body: str, page_out: str) -> str:
    seen: dict[str, int] = {}

    def box(m: re.Match) -> str:
        text = re.sub(r"<[^>]+>", "", body[m.end():m.end() + 160]).strip()[:60]
        digest = hashlib.md5(text.encode()).hexdigest()[:8]
        seen[digest] = seen.get(digest, 0) + 1
        key = f"{page_out}#{digest}" + (f"-{seen[digest]}" if seen[digest] > 1 else "")
        checked = "checked" if m.group(1).lower() == "x" else ""
        return f'<li class="task"><label><input type="checkbox" data-key="{key}" {checked}><span>'

    return re.sub(r"<li>\[( |x|X)\]\s*", box, body)


NO_FENCE = re.compile(r"^```.*?^```[ \t]*$", re.S | re.M)


def plain_text(md_text: str) -> str:
    t = re.sub(r"```.*?```", " ", md_text, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[#>*_`|]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def description(md_text: str, fallback: str) -> str:
    for block in re.split(r"\n\s*\n", re.sub(r"```.*?```", "", md_text, flags=re.S)):
        b = block.strip()
        if not b or b.startswith(("#", "|", ">", "<", "-", "!", "[!", "```")):
            continue
        text = plain_text(b)
        if len(text) > 60:
            return (text[:157].rsplit(" ", 1)[0] + "…") if len(text) > 160 else text
    return fallback


def nav_html(page_out: str, current: str, lang: str, have: set[str]) -> str:
    prefix = LANGS[lang]["prefix"]
    parts = []
    for section, items in NAV:
        links = [(s, l) for s, l in items if s in have]
        if not links:
            continue
        parts.append(f'<div class="nav-section"><div class="nav-title">{html.escape(tr(lang, section))}</div>')
        for src, label in links:
            active = ' class="nav-link active" aria-current="page"' if src == current else ' class="nav-link"'
            parts.append(f'<a{active} href="{rel(page_out, out_path(prefix + src))}">{html.escape(tr(lang, label))}</a>')
        parts.append("</div>")
    return "\n".join(parts)


def label_for(src: str, lang: str) -> str:
    for _, items in NAV:
        for s, label in items:
            if s == src:
                return tr(lang, label)
    return src


def page(template: str, **kw) -> str:
    for k, v in kw.items():
        template = template.replace("{{" + k + "}}", v)
    return template


def head_links(lang: str, en_src: str, both: bool) -> str:
    """canonical + hreflang alternates for one page."""
    def url(code: str) -> str:
        return SITE_URL + re.sub(r"index\.html$", "", out_path(LANGS[code]["prefix"] + en_src))

    out = [f'<link rel="canonical" href="{url(lang)}">']
    if both:
        out += [f'<link rel="alternate" hreflang="{code}" href="{url(code)}">' for code in LANGS]
        out.append(f'<link rel="alternate" hreflang="x-default" href="{url("en")}">')
    return "\n".join(out)


def build() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    for name in ("style.css", "app.js"):
        shutil.copy(SITE / name, OUT / "assets" / name)
    for asset in ("banner.svg", "og.png"):
        if (ROOT / "assets" / asset).exists():
            shutil.copy(ROOT / "assets" / asset, OUT / "assets" / asset)
    (OUT / "assets" / "code.css").write_text(HtmlFormatter(style="github-dark").get_style_defs(".codehilite"))
    (OUT / ".nojekyll").write_text("")

    layout = (SITE / "layout.html").read_text()
    extras = extra_sources()
    order = [s for s in nav_sources() if (ROOT / s).exists()]
    english = order + list(extras)
    missing = [s for s in nav_sources() if not (ROOT / s).exists()]
    if missing:
        print("  note: in NAV but not on disk:", ", ".join(missing))
    urls: list[str] = []
    total = 0

    for lang, cfg in LANGS.items():
        prefix, ui = cfg["prefix"], cfg["ui"]
        other = LANGS[cfg["other"]]
        have = {s for s in english if (ROOT / prefix / s).exists()}
        other_have = {s for s in english if (ROOT / other["prefix"] / s).exists()}
        known = {prefix + s for s in have}
        my_order = [s for s in order if s in have]
        search = []
        i18n = html.escape(json.dumps(ui, ensure_ascii=False), quote=False)

        for en_src in english:
            if en_src not in have:
                continue
            src = prefix + en_src
            md_text = (ROOT / src).read_text()
            title_match = re.search(r"^# (.+)$", md_text, re.M)
            title = re.sub(r"[*`]", "", title_match.group(1).strip() if title_match else label_for(en_src, lang))
            po = out_path(src)

            body, toc = convert(md_text, unicode_ids=(lang != "en"))
            en_title = title
            if lang != "en":
                en_text = (ROOT / en_src).read_text()
                m = re.search(r"^# (.+)$", en_text, re.M)
                en_title = re.sub(r"[*`]", "", m.group(1).strip()) if m else title
                en_ids, my_ids = heading_ids(convert(en_text)[0]), heading_ids(body)
                if len(en_ids) == len(my_ids):  # give translated headings the English ids so anchors match
                    for i, old in enumerate(my_ids):
                        tmp = f"__hid{i}__"
                        body = body.replace(f'id="{old}"', f'id="{tmp}"', 1).replace(f'href="#{old}"', f'href="#{tmp}"')
                        toc = toc.replace(f'href="#{old}"', f'href="#{tmp}"')
                    for i, new in enumerate(en_ids):
                        body, toc = body.replace(f"__hid{i}__", new), toc.replace(f"__hid{i}__", new)
                else:
                    print(f"  note: {src} has {len(my_ids)} headings, English has {len(en_ids)}; anchors not aligned")
            body = rewrite_links(body, src, po, known)
            body = checkboxes(body, po)
            body = body.replace("<table>", '<div class="table-wrap" tabindex="0"><table>').replace("</table>", "</table></div>")

            nav_current = extras.get(en_src, en_src)
            prev_next = ""
            if en_src in my_order:
                i = my_order.index(en_src)
                cells = []
                if i > 0:
                    p = my_order[i - 1]
                    cells.append(f'<a class="pn prev" href="{rel(po, out_path(prefix + p))}"><small>{ui["prev"]}</small><span>{html.escape(label_for(p, lang))}</span></a>')
                else:
                    cells.append("<span></span>")
                if i < len(my_order) - 1:
                    n = my_order[i + 1]
                    cells.append(f'<a class="pn next" href="{rel(po, out_path(prefix + n))}"><small>{ui["next"]}</small><span>{html.escape(label_for(n, lang))}</span></a>')
                prev_next = f'<nav class="prev-next">{"".join(cells)}</nav>'
            elif en_src in extras and extras[en_src] in have:
                parent = extras[en_src]
                prev_next = f'<nav class="prev-next"><a class="pn prev" href="{rel(po, out_path(prefix + parent))}"><small>{ui["prev"]}</small><span>{html.escape(label_for(parent, lang))}</span></a><span></span></nav>'

            section = next((sec for sec, items in NAV if any(x == nav_current for x, _ in items)), "")
            switch_to = out_path(other["prefix"] + (en_src if en_src in other_have else "README.md"))
            html_out = page(
                layout,
                title=html.escape(title), sitename=cfg["site"],
                desc=html.escape(description(md_text, cfg["desc"]), quote=True),
                pageurl=SITE_URL + po, headlinks=head_links(lang, en_src, en_src in other_have),
                root=rel(po, ""), lang=lang, fonts=BN_FONTS if lang == "bn" else "",
                home=rel(po, out_path(prefix + "README.md")),
                switch=rel(po, switch_to), switchlabel=cfg["other_label"], switchlang=cfg["other"],
                searchfile=f"assets/search.{lang}.json", i18n=i18n,
                ui_searchlabel=ui["searchlabel"], ui_search_ph=ui["search_ph"], ui_search=ui["search"],
                ui_toc=ui["toc"], ui_edit=ui["edit"], ui_hint=ui["hint"], ui_brand=ui["brand"],
                ui_skip=ui["skip"], ui_menu=ui["menu"], ui_theme=ui["theme"],
                nav=nav_html(po, nav_current, lang, have),
                section=html.escape(tr(lang, section)),
                content=body.replace('<a class="anchor"', f'<a class="anchor" aria-label="{ui["anchor"]}"')
                           .replace(' title="Permanent link"', ""),
                toc=toc, prevnext=prev_next,
                edit=f"{REPO}/blob/main/{src}",
            )
            dest = OUT / po
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(html_out)
            search.append({
                "t": title, "e": en_title if en_title != title else "", "u": po, "s": tr(lang, section),
                "h": [h.strip("# ").strip() for h in re.findall(r"^#{2,3} .+$", NO_FENCE.sub("", md_text), re.M)],
                "b": unicodedata.normalize("NFC", plain_text(md_text)),
            })
            urls.append(SITE_URL + po)
            total += 1

        (OUT / "assets" / f"search.{lang}.json").write_text(json.dumps(search, ensure_ascii=False))

        landing_file = SITE / ("index.html" if lang == "en" else f"index.{lang}.html")
        if landing_file.exists() and have:
            lp = out_path(prefix + "README.md")
            (OUT / lp).parent.mkdir(parents=True, exist_ok=True)
            (OUT / lp).write_text(page(
                landing_file.read_text(),
                root=rel(lp, ""), switch=rel(lp, out_path(other["prefix"] + "README.md")),
                switchlabel=cfg["other_label"], switchlang=cfg["other"],
                searchfile=f"assets/search.{lang}.json", i18n=i18n,
                headlinks=head_links(lang, "README.md", True),
                pageurl=SITE_URL + re.sub(r"index\.html$", "", lp),
                ui_skip=ui["skip"], ui_theme=ui["theme"], ui_searchlabel=ui["searchlabel"],
            ))
            urls.append(SITE_URL + re.sub(r"index\.html$", "", lp))
            total += 1

    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in sorted(set(urls))) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
    if (SITE / "404.html").exists():
        shutil.copy(SITE / "404.html", OUT / "404.html")
    print(f"built {total} pages into {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    build()
