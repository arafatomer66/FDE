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
        elif t == "README.md":
            new = rel(page_out, "index.html")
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


def nav_html(page_out: str, current: str) -> str:
    parts = []
    for section, items in NAV:
        parts.append(f'<div class="nav-section"><div class="nav-title">{section}</div>')
        for src, label in items:
            active = " active" if src == current else ""
            parts.append(f'<a class="nav-link{active}" href="{rel(page_out, out_path(src))}">{html.escape(label)}</a>')
        parts.append("</div>")
    return "\n".join(parts)


def label_for(src: str) -> str:
    for _, items in NAV:
        for s, label in items:
            if s == src:
                return label
    return src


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
    sources = all_sources()
    known = set(sources)
    search = []

    for src in sources:
        md_text = (ROOT / src).read_text()
        title_match = re.search(r"^# (.+)$", md_text, re.M)
        title = title_match.group(1).strip() if title_match else label_for(src)
        po = out_path(src)

        md = markdown.Markdown(
            extensions=["tables", "fenced_code", "codehilite", "toc", "sane_lists", "attr_list"],
            extension_configs={
                "codehilite": {"guess_lang": False, "css_class": "codehilite"},
                "toc": {"toc_depth": "2-3", "permalink": "#", "permalink_class": "anchor"},
            },
        )
        body = md.convert(fix_lists(md_text))
        body = rewrite_links(body, src, po, known)
        body = checkboxes(body, po)
        body = callouts(body)
        body = wrap_tables(body)

        toc = md.toc if md.toc_tokens and sum(1 for _ in md.toc_tokens) else ""
        prev_next = ""
        if src in ORDER:
            i = ORDER.index(src)
            cells = []
            if i > 0:
                p = ORDER[i - 1]
                cells.append(f'<a class="pn prev" href="{rel(po, out_path(p))}"><small>Previous</small><span>{html.escape(label_for(p))}</span></a>')
            else:
                cells.append("<span></span>")
            if i < len(ORDER) - 1:
                n = ORDER[i + 1]
                cells.append(f'<a class="pn next" href="{rel(po, out_path(n))}"><small>Next</small><span>{html.escape(label_for(n))}</span></a>')
            prev_next = f'<nav class="prev-next">{"".join(cells)}</nav>'

        section = next((s for s, items in NAV if any(x == src for x, _ in items)), "")
        html_out = page(
            layout,
            title=html.escape(re.sub(r"[*`]", "", title)),
            root=rel(po, ""),
            nav=nav_html(po, src),
            section=section,
            content=body,
            toc=toc,
            prevnext=prev_next,
            edit=f"{REPO}/blob/main/{src}",
        )
        dest = OUT / po
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html_out)
        search.append({"t": re.sub(r"[*`]", "", title), "u": po, "s": section, "h": headings_for_search(md_text)})

    (OUT / "assets" / "search.json").write_text(json.dumps(search))

    # Landing page
    landing = (SITE / "index.html").read_text()
    (OUT / "index.html").write_text(page(landing, nav=nav_html("index.html", "")))
    print(f"built {len(sources) + 1} pages into {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    build()
