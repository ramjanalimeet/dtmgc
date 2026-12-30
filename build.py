#!/usr/bin/env python3
"""Build the static site.

Each file in src/pages/ starts with a JSON comment holding its metadata:
    <!--{"title": "...", "description": "...", "nav": "course", "path": "course"}-->
The rest of the file is the page's <main> content. This script wraps it with the
shared head, header and footer from src/partials/ and writes <name>.html to the
repository root. Course scorecard and hole explorer markup come from
src/data/course.json.

Usage: python3 build.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
SITE = "https://dtmgc.co.uk/"
NAV = [
    ("course", "course.html", "Course"),
    ("visitors", "visitors.html", "Visitors"),
    ("membership", "membership.html", "Membership"),
    ("clubhouse", "clubhouse.html", "Clubhouse"),
    ("societies", "societies.html", "Societies"),
    ("pro", "professional.html", "Pro Shop"),
    ("contact", "contact.html", "Contact"),
]


def nav_html(active):
    out = []
    for key, href, label in NAV:
        cur = ' aria-current="page"' if key == active else ""
        out.append(f'<a href="{href}"{cur}>{label}</a>')
    return "\n      ".join(out)


def course_partials():
    holes = json.loads((SRC / "data" / "course.json").read_text())
    tees = ["white", "yellow", "red"]

    def tot(rng, tee, field):
        vals = [h[tee][field] for h in holes if rng[0] <= h["hole"] <= rng[1] and tee in h]
        return sum(vals)

    # Scorecard table
    rows = []
    def row(h):
        cells = [f'<th scope="row">{h["hole"]}</th>']
        for t in tees:
            d = h.get(t)
            cells.append(f'<td class="t-{t}">{d["yards"] if d else "–"}</td>')
        w = h["white"]
        cells.append(f'<td>{w["par"]}</td><td>{w["si"]}</td>')
        if h.get("red"):
            cells.append(f'<td class="muted">{h["red"]["par"]} / {h["red"]["si"]}</td>')
        else:
            cells.append('<td class="muted">–</td>')
        return "<tr>" + "".join(cells) + "</tr>"

    def sub(label, rng):
        # Flag totals that are missing a hole (hole 14 has no red tee data)
        def mark(t):
            return "*" if any(t not in h for h in holes if rng[0] <= h["hole"] <= rng[1]) else ""
        c = [f'<th scope="row">{label}</th>']
        for t in tees:
            c.append(f'<td class="t-{t}">{tot(rng, t, "yards"):,}{mark(t)}</td>')
        c.append(f'<td>{tot(rng, "white", "par")}</td><td></td><td class="muted">{tot(rng, "red", "par")}{mark("red")}</td>')
        return '<tr class="subtotal">' + "".join(c) + "</tr>"

    for h in holes[:9]:
        rows.append(row(h))
    rows.append(sub("Out", (1, 9)))
    for h in holes[9:]:
        rows.append(row(h))
    rows.append(sub("In", (10, 18)))
    rows.append(sub("Total", (1, 18)).replace('class="subtotal"', 'class="subtotal total"'))
    scorecard = (
        '<div class="table-scroll"><table class="scorecard">'
        '<caption class="sr-only">Doncaster Town Moor scorecard, yardages by tee</caption>'
        '<thead><tr><th scope="col">Hole</th><th scope="col" class="t-white">White</th>'
        '<th scope="col" class="t-yellow">Yellow</th><th scope="col" class="t-red">Red</th>'
        '<th scope="col">Par</th><th scope="col">SI</th><th scope="col">Red par / SI</th></tr></thead>'
        "<tbody>" + "".join(rows) + "</tbody></table></div>"
    )

    # Hole explorer: tabs + panels
    tabs, panels = [], []
    for h in holes:
        n = h["hole"]
        sel = "true" if n == 1 else "false"
        tabs.append(
            f'<button role="tab" id="tab-{n}" aria-controls="hole-{n}" aria-selected="{sel}" '
            f'tabindex="{0 if n == 1 else -1}">{n}</button>'
        )
        tee_rows = []
        for t in tees:
            d = h.get(t)
            if d:
                tee_rows.append(
                    f'<li class="t-{t}"><span class="tee-dot"></span><strong>{t.title()}</strong>'
                    f'<span>{d["yards"]} yds <small>({d["metres"]}m)</small></span>'
                    f'<span>Par {d["par"]}</span><span>SI {d["si"]}</span></li>'
                )
        w = h["white"]
        src = (f'https://player.vimeo.com/video/{h["vimeo"]}?h={h["h"]}'
               "&dnt=1&title=0&byline=0&portrait=0&autoplay=1&muted=1&loop=1&playsinline=1")
        panels.append(
            f'<div role="tabpanel" class="hole-panel" id="hole-{n}" aria-labelledby="tab-{n}"{"" if n == 1 else " hidden"}>'
            f'<div class="hole-video" data-src="{html.escape(src)}" data-title="Hole {n} flyover">'
            f'<button class="play" aria-label="Play hole {n} flyover"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>'
            f'<span>Play hole {n} flyover</span></button></div>'
            f'<div class="hole-info"><span class="eyebrow">Hole {n}</span>'
            f'<div class="hole-big"><strong>Par {w["par"]}</strong><span>{w["yards"]} yards from the whites</span></div>'
            f'<ul class="tee-list">{"".join(tee_rows)}</ul>'
            f'<div class="hole-nav"><button class="btn btn-outline btn-sm" data-step="-1"{" disabled" if n == 1 else ""}>← Previous</button>'
            f'<button class="btn btn-green btn-sm" data-step="1"{" disabled" if n == 18 else ""}>Next hole →</button></div>'
            "</div></div>"
        )
    explorer = (
        '<div class="hole-explorer"><div class="hole-tabs" role="tablist" aria-label="Choose a hole">'
        + "".join(tabs) + "</div>" + "".join(panels) + "</div>"
    )
    totals = {
        "white_yards": f'{tot((1, 18), "white", "yards"):,}',
        "yellow_yards": f'{tot((1, 18), "yellow", "yards"):,}',
        "red_yards": f'{tot((1, 18), "red", "yards"):,}',
        "par": str(tot((1, 18), "white", "par")),
    }
    return scorecard, explorer, totals


def build():
    head = (SRC / "partials" / "head.html").read_text()
    header = (SRC / "partials" / "header.html").read_text()
    footer = (SRC / "partials" / "footer.html").read_text()
    scorecard, explorer, totals = course_partials()
    built = []
    for page in sorted((SRC / "pages").glob("*.html")):
        text = page.read_text()
        m = re.match(r"\s*<!--(\{.*?\})-->\s*", text, re.S)
        if not m:
            raise SystemExit(f"{page.name}: missing metadata comment")
        meta = json.loads(m.group(1))
        body = text[m.end():]
        body = body.replace("{{scorecard}}", scorecard).replace("{{hole_explorer}}", explorer)
        for k, v in totals.items():
            body = body.replace("{{" + k + "}}", v)
        path = meta.get("path", page.stem)
        canonical = SITE if path == "index" else SITE + path
        out = (
            head.replace("{{title}}", html.escape(meta["title"]))
            .replace("{{description}}", html.escape(meta["description"]))
            .replace("{{canonical}}", canonical)
            .replace("{{extra_head}}", meta.get("extra_head", ""))
            + header.replace("{{nav}}", nav_html(meta.get("nav", "")))
            + '<main id="main">\n' + body.rstrip() + "\n</main>\n"
            + footer
        )
        leftover = re.findall(r"\{\{[^}]+\}\}", out)
        if leftover:
            raise SystemExit(f"{page.name}: unresolved placeholders {leftover}")
        (ROOT / page.name).write_text(out)
        built.append(page.name)
    print("Built:", ", ".join(built))


if __name__ == "__main__":
    build()
