"""Build the FDE website from the repo's markdown into docs/ (served by GitHub Pages).

    pip install -r site/requirements.txt
    python site/build.py

One source of truth: edit the .md files, rebuild, commit docs/.
"""

from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

import markdown
from markdown.extensions.toc import slugify_unicode
from pygments.formatters import HtmlFormatter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs"
SITE = ROOT / "site"
REPO = "https://github.com/arafatomer66/FDE"
BASE = "/FDE/"  # GitHub Pages project path

# Navigation: (section, [(source md, short label)])
NAV = [
    ("Start", [
        ("guide/17-completing-a-project.md", "Completing a project"),
        ("ROADMAP.md", "12 week roadmap"),
        ("SKILLS-MATRIX.md", "Skills matrix"),
        ("PREREQUISITES.md", "Starting from zero"),
    ]),
    ("Role", [
        ("guide/00-what-is-an-fde.md", "00 · What an FDE is"),
        ("guide/01-mindset.md", "01 · Mindset"),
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
        ("guide/20-workflow-automation.md", "20 · Workflow automation"),
    ]),
    ("Deliver", [
        ("guide/10-delivery-methodology.md", "10 · Delivery methodology"),
        ("guide/11-adoption-and-scale.md", "11 · Adoption and scale"),
        ("guide/12-production-readiness.md", "12 · Production readiness"),
        ("guide/15-engagement-playbook.md", "15 · Engagement playbook"),
        ("guide/16-regulated-industries.md", "16 · Regulated industries"),
        ("guide/17-completing-a-project.md", "17 · Completing a project"),
    ]),
    ("Career", [
        ("guide/13-customer-skills.md", "13 · Customer skills"),
        ("guide/14-getting-the-job.md", "14 · Getting the job"),
        ("guide/21-gtm-engineering.md", "21 · GTM engineering"),
        ("INTERVIEW.md", "Interview kit"),
    ]),
    ("Practice", [
        ("labs/README.md", "Labs"),
        ("case-study/README.md", "Worked case study"),
        ("projects/README.md", "Portfolio projects"),
        ("REAL-WORLD.md", "Real world lessons"),
    ]),
    ("Templates", [
        ("templates/README.md", "All templates"),
        ("templates/pilot-plan.md", "Pilot plan"),
        ("templates/discovery-questions.md", "Discovery questions"),
        ("templates/use-case-scorecard.md", "Use case scorecard"),
        ("templates/baseline-capture.md", "Baseline capture"),
        ("templates/risk-register.md", "Risk register"),
        ("templates/weekly-status.md", "Weekly update"),
        ("templates/solution-spec.md", "Solution spec"),
        ("templates/handoff.md", "Handoff"),
    ]),
    ("Reference", [
        ("RESOURCES.md", "Resources"),
        ("GLOSSARY.md", "Glossary"),
    ]),
]

# Languages: code -> (path prefix in repo and site, UI strings, nav label translations)
LANGS = {
    "en": {
        "prefix": "", "name": "English", "other": "bn", "other_label": "বাংলা",
        "ui": {"search": "Search the guide", "search_ph": "Search modules, labs, templates…", "toc": "On this page",
               "edit": "Edit this page on GitHub", "prev": "Previous", "next": "Next", "brand": "Field Guide",
               "hint": "to move · ↵ to open · esc to close", "real": "Real cases", "done": "Checklist",
               "copy": "Copy", "copied": "Copied", "none": "No matches"},
        "labels": {},
    },
    "bn": {
        "prefix": "bn/", "name": "বাংলা", "other": "en", "other_label": "English",
        "ui": {"search": "গাইডে খুঁজুন", "search_ph": "মডিউল, ল্যাব, টেমপ্লেট খুঁজুন…", "toc": "এই পেজে",
               "edit": "GitHub এ এই পেজ এডিট করুন", "prev": "আগের", "next": "পরের", "brand": "ফিল্ড গাইড",
               "hint": "দিয়ে ওঠানামা · ↵ খুলতে · esc বন্ধ করতে", "real": "বাস্তব ঘটনা", "done": "চেকলিস্ট",
               "copy": "কপি", "copied": "কপি হয়েছে", "none": "কিছু পাওয়া যায়নি"},
        "labels": {
            "Start": "শুরু", "Role": "রোল", "Build": "বিল্ড", "Deliver": "ডেলিভারি", "Career": "ক্যারিয়ার",
            "Practice": "প্র্যাকটিস", "Templates": "টেমপ্লেট", "Reference": "রেফারেন্স",
            "Completing a project": "একটা প্রজেক্ট শেষ করা", "12 week roadmap": "১২ সপ্তাহের রোডম্যাপ",
            "Skills matrix": "স্কিলস ম্যাট্রিক্স", "Starting from zero": "একদম শূন্য থেকে শুরু",
            "00 · What an FDE is": "00 · FDE কী", "01 · Mindset": "01 · মাইন্ডসেট",
            "02 · Engineering foundations": "02 · ইঞ্জিনিয়ারিং ভিত্তি",
            "03 · Capabilities and limits": "03 · AI কী পারে, কী পারে না",
            "04 · Building with LLM APIs": "04 · LLM API দিয়ে বিল্ড", "05 · Platform decisions": "05 · প্ল্যাটফর্ম সিদ্ধান্ত",
            "06 · Coding agents": "06 · Coding agent", "07 · Customer systems": "07 · কাস্টমারের সিস্টেম",
            "08 · Packaging": "08 · প্যাকেজিং", "09 · Evaluation": "09 · Evaluation",
            "18 · Requirements and architecture": "18 · Requirements ও architecture",
            "19 · Full stack delivery": "19 · Full stack ডেলিভারি", "20 · Workflow automation": "20 · Workflow automation",
            "10 · Delivery methodology": "10 · ডেলিভারি পদ্ধতি", "11 · Adoption and scale": "11 · Adoption ও scale",
            "12 · Production readiness": "12 · Production প্রস্তুতি", "15 · Engagement playbook": "15 · Engagement playbook",
            "16 · Regulated industries": "16 · Regulated ইন্ডাস্ট্রি", "17 · Completing a project": "17 · প্রজেক্ট শেষ করা",
            "13 · Customer skills": "13 · কাস্টমার স্কিল", "14 · Getting the job": "14 · চাকরি পাওয়া",
            "21 · GTM engineering": "21 · GTM engineering", "Interview kit": "ইন্টারভিউ কিট",
            "Labs": "ল্যাব", "Worked case study": "পুরো একটা কেস স্টাডি", "Portfolio projects": "পোর্টফোলিও প্রজেক্ট",
            "Real world lessons": "বাস্তব দুনিয়ার শিক্ষা", "All templates": "সব টেমপ্লেট", "Pilot plan": "Pilot plan",
            "Discovery questions": "Discovery প্রশ্ন", "Use case scorecard": "Use case scorecard",
            "Baseline capture": "Baseline capture", "Risk register": "Risk register", "Weekly update": "সাপ্তাহিক আপডেট",
            "Solution spec": "Solution spec", "Handoff": "Handoff", "Resources": "রিসোর্স", "Glossary": "শব্দকোষ",
        },
    },
}
BN_FONTS = '<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600&family=Noto+Serif+Bengali:wght@500;600;700&display=swap" rel="stylesheet">'

# Reading order for prev / next
ORDER = [
    "guide/00-what-is-an-fde.md", "guide/01-mindset.md", "guide/17-completing-a-project.md",
    "guide/02-engineering-foundations.md", "guide/03-ai-capabilities-and-limits.md",
    "guide/04-building-with-llm-apis.md", "guide/05-platform-decisions.md",
    "guide/06-coding-agents-in-customer-repos.md", "guide/07-connecting-customer-systems.md",
    "guide/18-requirements-and-solution-architecture.md", "guide/19-full-stack-delivery.md",
    "guide/20-workflow-automation.md",
    "guide/08-packaging-reuse.md", "guide/09-evaluation.md", "guide/10-delivery-methodology.md",
    "guide/11-adoption-and-scale.md", "guide/12-production-readiness.md",
    "guide/15-engagement-playbook.md", "guide/16-regulated-industries.md",
    "guide/13-customer-skills.md", "guide/21-gtm-engineering.md", "guide/14-getting-the-job.md",
]


def out_path(src: str) -> str:
    """Repo relative .md path -> site relative .html path."""
    p = Path(src)
    if p.name == "README.md":
        return str(p.parent / "index.html") if str(p.parent) != "." else "index.html"
    return str(p.with_suffix(".html")).lower()


def all_sources() -> list[str]:
    seen, out = set(), []
    for _, items in NAV:
        for src, _ in items:
            if src not in seen:
                seen.add(src)
                out.append(src)
    return out


def rel(from_out: str, to_out: str) -> str:
    depth = from_out.count("/")
    return "../" * depth + to_out


def fix_lists(md_text: str) -> str:
    """Python-Markdown needs a blank line before a list; GitHub doesn't. Add one."""
    out, prev = [], ""
    in_code = False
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


def rewrite_links(body: str, src: str, page_out: str, known: set[str]) -> str:
    src_dir = Path(src).parent

    def fix(m: re.Match) -> str:
        attr, url = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|#)", url):
            return m.group(0)
        path, _, anchor = url.partition("#")
        target = (src_dir / path).resolve().relative_to(ROOT) if path else Path(src)
        t = str(target)
        if (ROOT / t).is_dir():
            readme = f"{t}/README.md" if t != "." else "README.md"
            if readme in known:
                new = rel(page_out, out_path(readme))
            else:
                new = f"{REPO}/tree/main/{t}"
        elif t.endswith(".md") and t in known:
            new = rel(page_out, out_path(t))
        elif t in ("README.md", "bn/README.md"):
            new = rel(page_out, out_path(t))
        else:
            new = f"{REPO}/blob/main/{t}"
        if anchor:
            new += "#" + anchor
        return f'{attr}="{new}"'

    return re.sub(r'(href|src)="([^"]+)"', fix, body)


def checkboxes(body: str, page_out: str) -> str:
    n = 0

    def box(m: re.Match) -> str:
        nonlocal n
        n += 1
        checked = "checked" if m.group(1).lower() == "x" else ""
        key = f"{page_out}#{n}"
        return f'<li class="task"><label><input type="checkbox" data-key="{key}" {checked}><span>'

    body = re.sub(r"<li>\[( |x|X)\]\s*", box, body)
    return body


def callouts(body: str) -> str:
    # markdown blockquotes that start with bold become styled notes
    return body.replace("<blockquote>", '<blockquote class="note">')


def wrap_tables(body: str) -> str:
    return body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")


def headings_for_search(md_text: str) -> list[str]:
    return [h.strip("# ").strip() for h in re.findall(r"^#{2,3} .+$", md_text, re.M)][:30]


def tr(lang: str, text: str) -> str:
    return LANGS[lang]["labels"].get(text, text)


def nav_html(page_out: str, current: str, lang: str = "en", have: set[str] | None = None) -> str:
    """current and have are English source paths; pages missing in this language are skipped."""
    prefix = LANGS[lang]["prefix"]
    parts = []
    for section, items in NAV:
        parts.append(f'<div class="nav-section"><div class="nav-title">{html.escape(tr(lang, section))}</div>')
        for src, label in items:
            if have is not None and src not in have:
                continue
            active = " active" if src == current else ""
            href = rel(page_out, out_path(prefix + src))
            parts.append(f'<a class="nav-link{active}" href="{href}">{html.escape(tr(lang, label))}</a>')
        parts.append("</div>")
    return "\n".join(parts)


def label_for(src: str, lang: str = "en") -> str:
    for _, items in NAV:
        for s, label in items:
            if s == src:
                return tr(lang, label)
    return src


def heading_ids(body: str) -> list[str]:
    return re.findall(r'<h[1-6] id="([^"]*)"', body)


def convert(md_text: str, unicode_ids: bool = False):
    toc_cfg = {"toc_depth": "2-3", "permalink": "#", "permalink_class": "anchor"}
    if unicode_ids:
        toc_cfg["slugify"] = slugify_unicode
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "codehilite", "toc", "sane_lists", "attr_list"],
        extension_configs={"codehilite": {"guess_lang": False, "css_class": "codehilite"}, "toc": toc_cfg},
    )
    body = md.convert(fix_lists(md_text))
    return body, (md.toc if md.toc_tokens else "")


def page(template: str, **kw) -> str:
    for k, v in kw.items():
        template = template.replace("{{" + k + "}}", v)
    return template


def build() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)

    shutil.copy(SITE / "style.css", OUT / "assets" / "style.css")
    shutil.copy(SITE / "app.js", OUT / "assets" / "app.js")
    shutil.copy(ROOT / "assets" / "banner.svg", OUT / "assets" / "banner.svg")
    (OUT / "assets" / "code.css").write_text(
        HtmlFormatter(style="github-dark").get_style_defs(".codehilite")
    )
    (OUT / ".nojekyll").write_text("")

    layout = (SITE / "layout.html").read_text()
    english = all_sources()
    total = 0

    for lang, cfg in LANGS.items():
        prefix, ui = cfg["prefix"], cfg["ui"]
        have = {src for src in english if (ROOT / prefix / src).exists()}
        known = {prefix + src for src in have}
        other = LANGS[cfg["other"]]
        other_have = {src for src in english if (ROOT / other["prefix"] / src).exists()}
        search = []

        for en_src in english:
            if en_src not in have:
                continue
            src = prefix + en_src
            md_text = (ROOT / src).read_text()
            title_match = re.search(r"^# (.+)$", md_text, re.M)
            title = title_match.group(1).strip() if title_match else label_for(en_src, lang)
            po = out_path(src)

            body, toc = convert(md_text, unicode_ids=(lang != "en"))
            if lang != "en":
                # give translated headings the English ids, so anchors match across languages
                en_ids = heading_ids(convert((ROOT / en_src).read_text())[0])
                my_ids = heading_ids(body)
                if len(en_ids) == len(my_ids):
                    for i, (old, new) in enumerate(zip(my_ids, en_ids)):
                        tmp = f"__hid{i}__"
                        body = body.replace(f'id="{old}"', f'id="{tmp}"', 1).replace(f'href="#{old}"', f'href="#{tmp}"')
                        toc = toc.replace(f'href="#{old}"', f'href="#{tmp}"')
                    for i, new in enumerate(en_ids):
                        body = body.replace(f"__hid{i}__", new)
                        toc = toc.replace(f"__hid{i}__", new)
                else:
                    print(f"  note: {src} has {len(my_ids)} headings, English has {len(en_ids)}; anchors not aligned")
            body = rewrite_links(body, src, po, known)
            body = checkboxes(body, po)
            body = callouts(body)
            body = wrap_tables(body)

            prev_next = ""
            order = [o for o in ORDER if o in have]
            if en_src in order:
                i = order.index(en_src)
                cells = []
                if i > 0:
                    p = order[i - 1]
                    cells.append(f'<a class="pn prev" href="{rel(po, out_path(prefix + p))}"><small>{ui["prev"]}</small><span>{html.escape(label_for(p, lang))}</span></a>')
                else:
                    cells.append("<span></span>")
                if i < len(order) - 1:
                    n = order[i + 1]
                    cells.append(f'<a class="pn next" href="{rel(po, out_path(prefix + n))}"><small>{ui["next"]}</small><span>{html.escape(label_for(n, lang))}</span></a>')
                prev_next = f'<nav class="prev-next">{"".join(cells)}</nav>'

            section = next((sec for sec, items in NAV if any(x == en_src for x, _ in items)), "")
            switch_to = out_path(other["prefix"] + en_src) if en_src in other_have else out_path(other["prefix"] + "README.md")
            html_out = page(
                layout,
                title=html.escape(re.sub(r"[*`]", "", title)),
                root=rel(po, ""),
                lang=lang,
                fonts=BN_FONTS if lang == "bn" else "",
                home=rel(po, out_path(prefix + "README.md")),
                switch=rel(po, switch_to),
                switchlabel=cfg["other_label"],
                searchfile=f"assets/search.{lang}.json",
                i18n=html.escape(json.dumps(ui, ensure_ascii=False), quote=False),
                ui_search=ui["search"], ui_search_ph=ui["search_ph"], ui_toc=ui["toc"], ui_edit=ui["edit"],
                ui_hint=ui["hint"], ui_brand=ui["brand"],
                nav=nav_html(po, en_src, lang, have),
                section=html.escape(tr(lang, section)),
                content=body,
                toc=toc,
                prevnext=prev_next,
                edit=f"{REPO}/blob/main/{src}",
            )
            dest = OUT / po
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(html_out)
            search.append({"t": re.sub(r"[*`]", "", title), "u": po, "s": tr(lang, section), "h": headings_for_search(md_text)})
            total += 1

        (OUT / "assets" / f"search.{lang}.json").write_text(json.dumps(search, ensure_ascii=False))

        # Landing page for this language
        landing_file = SITE / ("index.html" if lang == "en" else f"index.{lang}.html")
        if landing_file.exists() and have:
            lp = out_path(prefix + "README.md")
            (OUT / lp).parent.mkdir(parents=True, exist_ok=True)
            (OUT / lp).write_text(page(
                landing_file.read_text(),
                root=rel(lp, ""), switch=rel(lp, out_path(other["prefix"] + "README.md")),
                switchlabel=cfg["other_label"], searchfile=f"assets/search.{lang}.json",
                i18n=html.escape(json.dumps(ui, ensure_ascii=False), quote=False),
            ))
            total += 1

    print(f"built {total} pages into {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    build()
