#!/usr/bin/env python3
"""Build index.html from the Markdown pages in this folder (album builder).

Stdlib only. Run from the album folder, or pass the album folder:
    python -I build_album.py
    python -I build_album.py "C:/path/to/album"

Markdown stays the source of truth. Re-run this script after any page changes.
"""
import html
import json
import os
import pathlib
import posixpath
import re
import sys

# Album folder: the first argument if given, otherwise the folder this script is in.
ROOT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent
OUT = ROOT / "index.html"

# ---- Album settings: change these for a new album -------------------------
ALBUM_TITLE = "DSA Album"                       # browser tab, brand name, home heading
ALBUM_MARK = "DSA"                              # short text inside the logo square
ALBUM_KICKER = "Java · SSE interview prep"      # small line above the home heading
ALBUM_HOME_BLURB = ("Work through one section at a time. Mark each page as you go, "
                    "and the rings fill up as you learn it.")
STORAGE_KEY = "dsa-album-progress"              # localStorage key for progress
HUB_URL = "https://thisislight.github.io/dsa-album/"  # link back to the Switch 1.0 hub ("" to hide it)
HUB_LABEL = "Switch 1.0"                        # text of that link
# ---------------------------------------------------------------------------

GROUP_NAMES = {
    "1-java-toolkit": "Java toolkit",
    "2-data-structures": "Data structures",
    "3-algorithms": "Algorithms and patterns",
    "4-pattern-cheatsheet": "Pattern cheat sheet",
    "5-interview-mechanics": "Interview mechanics",
    "6-lld-patterns": "Real-world problems",
    "7-problem-bank": "Problem bank",
}

GROUP_SHORT = {
    "1-java-toolkit": "Java toolkit",
    "2-data-structures": "Data structures",
    "3-algorithms": "Algorithms",
    "4-pattern-cheatsheet": "Cheat sheet",
    "5-interview-mechanics": "Mechanics",
    "6-lld-patterns": "Real-world problems",
    "7-problem-bank": "Problem bank",
}

GROUP_BLURBS = {
    "1-java-toolkit": "The operations and syntax behind every collection and utility you use in a solution.",
    "2-data-structures": "How each structure is stored, accessed and changed, and what it is good for.",
    "3-algorithms": "Techniques grouped by the objective a problem asks for, with recognition cues.",
    "4-pattern-cheatsheet": "A lookup from problem wording to technique. Use it on any new problem.",
    "5-interview-mechanics": "Complexity tables, constraint mapping and the talk-through script.",
    "6-lld-patterns": "Practical problems from real systems, such as caches, rate limiters and feeds, with Java skeletons.",
    "7-problem-bank": "Your practice log, filled in as problems are solved.",
}

LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
CODE_RE = re.compile(r"`([^`]+)`")
LIST_RE = re.compile(r"^\s*([-*]|\d+\.)\s+")
HEAD_RE = re.compile(r"^(#{1,3})\s+(.*)")


def page_id(rel):
    """'1-java-toolkit/01-arrays.md' -> '1-java-toolkit--01-arrays'."""
    return rel[:-3].replace("/", "--")


def fmt(text, cur_dir):
    """Escape, then turn Markdown links and bold into HTML."""
    text = html.escape(text, quote=False)

    def link(m):
        label, target = m.group(1), m.group(2)
        if target.endswith(".md"):
            resolved = posixpath.normpath(posixpath.join(cur_dir, target))
            return f'<a href="#{page_id(resolved)}">{label}</a>'
        return f'<a href="{target}" target="_blank" rel="noopener">{label}</a>'

    text = LINK_RE.sub(link, text)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)


def inline(text, cur_dir):
    """Split out `code` spans so their contents are never formatted."""
    out, pos = [], 0
    for m in CODE_RE.finditer(text):
        out.append(fmt(text[pos:m.start()], cur_dir))
        out.append("<code>" + html.escape(m.group(1), quote=False) + "</code>")
        pos = m.end()
    out.append(fmt(text[pos:], cur_dir))
    return "".join(out)


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_block_start(line):
    s = line.strip()
    return (
        s.startswith("```")
        or s.startswith("#")
        or s.startswith("|")
        or s.startswith("<details")
        or bool(LIST_RE.match(line))
    )


def render_blocks(lines, cur_dir):
    out = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        s = line.strip()

        if not s:
            i += 1
            continue

        # fenced code (diagrams and Java templates)
        if s.startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append(
                '<div class="codewrap"><button class="copy" type="button">Copy</button>'
                "<pre><code>" + html.escape("\n".join(buf), quote=False) + "</code></pre></div>"
            )
            continue

        # headings: page H1 is handled by the caller, so demote the rest
        m = HEAD_RE.match(s)
        if m:
            level = min(len(m.group(1)) + 1, 4)
            out.append(f"<h{level}>{inline(m.group(2), cur_dir)}</h{level}>")
            i += 1
            continue

        # recall answers
        if s.startswith("<details"):
            start = i
            i += 1
            body = []
            while i < n and not lines[i].strip().startswith("</details>"):
                raw = lines[i]
                if "<summary>" not in raw:
                    body.append(raw)
                i += 1
            i += 1
            # Some pages write the question inside the dropdown. When the line before the
            # dropdown is the "## Recall" heading, move the question out, above the answer.
            prev = next((ln.strip() for ln in reversed(lines[:start]) if ln.strip()), "")
            if prev.startswith("#"):
                k = next((j for j, ln in enumerate(body) if ln.strip()), None)
                if k is not None and "?" in body[k]:
                    cut = body[k].index("?") + 1
                    out.append(render_blocks([body[k][:cut].strip()], cur_dir))
                    body[k] = body[k][cut:].strip()
            out.append(
                '<details class="answer"><summary>Show answer</summary>'
                + render_blocks(body, cur_dir)
                + "</details>"
            )
            continue

        # tables
        if s.startswith("|") and i + 1 < n and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            header = split_row(s)
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            t = ['<div class="tablewrap"><table><thead><tr>']
            t += [f"<th>{inline(c, cur_dir)}</th>" for c in header]
            t.append("</tr></thead><tbody>")
            for r in rows:
                t.append("<tr>" + "".join(f"<td>{inline(c, cur_dir)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue

        # lists
        if LIST_RE.match(line):
            ordered = bool(re.match(r"^\s*\d+\.", line))
            tag = "ol" if ordered else "ul"
            items = []
            while i < n and LIST_RE.match(lines[i]):
                items.append(LIST_RE.sub("", lines[i], count=1).strip())
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(it, cur_dir)}</li>" for it in items) + f"</{tag}>")
            continue

        # paragraph
        buf = [s]
        i += 1
        while i < n and lines[i].strip() and not is_block_start(lines[i]):
            buf.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(buf), cur_dir) + "</p>")
    return "".join(out)


def snippet(body):
    """First list item or paragraph of a page, as plain text, for lesson cards."""
    m = re.search(r"<(li|p)>(.*?)</\1>", body, re.S)
    if not m:
        return ""
    text = html.unescape(re.sub(r"<[^>]+>", "", m.group(2)))
    text = re.sub(r"\s+", " ", text).strip()
    return text if len(text) <= 120 else text[:117].rstrip() + "…"


def load_pages():
    paths = [ROOT / "README.md"] + sorted(
        p for p in ROOT.rglob("*.md") if p != ROOT / "README.md"
    )
    pages = []
    for p in paths:
        rel = p.relative_to(ROOT).as_posix()
        cur_dir = posixpath.dirname(rel)
        group_key = rel.split("/")[0] if "/" in rel else ""
        group = GROUP_NAMES.get(group_key, "Start")
        lines = []
        tags = []
        lgroup, lsub = "", ""
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.startswith("Status:"):
                continue
            if ln.startswith("Tags:"):
                # "Tags: search, two pointers" -> ["search", "two pointers"]
                tags = [t.strip().lower() for t in ln[5:].split(",") if t.strip()]
                continue
            if ln.startswith("Group:"):
                # "Group: Graphs > Traversal" -> heading "Graphs", sub-heading "Traversal" in the lesson list
                parts = [x.strip() for x in ln[6:].split(">")]
                lgroup = parts[0]
                lsub = parts[1] if len(parts) > 1 else ""
                continue
            lines.append(ln)
        if rel == "README.md":
            # the home page shows the intro only; the tabs replace the index list
            cut = next((i for i, ln in enumerate(lines) if ln.startswith("## Index")), len(lines))
            lines = lines[:cut]
        title = ALBUM_TITLE
        for idx, ln in enumerate(lines):
            if ln.startswith("# "):
                title = ln[2:].strip()
                # the lesson list already shows the position, so drop the file number ("00 Arrays" -> "Arrays")
                if rel != "README.md":
                    title = re.sub(r"^\d+\s+", "", title)
                del lines[idx]
                break
        body = render_blocks(lines, cur_dir)
        plain = re.sub(r"<[^>]+>", " ", body)
        plain = html.unescape(re.sub(r"\s+", " ", plain)).lower()
        # tags are searchable too, so "two pointers" finds every page carrying that tag
        plain = plain + " " + " ".join(tags)
        pages.append({
            "id": "README" if rel == "README.md" else page_id(rel),
            "title": title,
            "tags": tags,
            "lgroup": lgroup,
            "lsub": lsub,
            "group_key": group_key,
            "group": group,
            "body": body,
            "text": plain,
            "snippet": snippet(body),
            "is_home": rel == "README.md",
        })
    return pages


def build():
    pages = load_pages()
    home = next(p for p in pages if p["is_home"])
    topic_pages = [p for p in pages if not p["is_home"]]

    groups = []
    for key, name in GROUP_NAMES.items():
        ids = [p["id"] for p in topic_pages if p["group_key"] == key]
        if ids:
            groups.append({"key": key, "name": name, "blurb": GROUP_BLURBS.get(key, ""), "ids": ids})

    # topic page sections (the right-hand content of a course view)
    sections = []
    for p in topic_pages:
        buttons = "".join(
            f'<button type="button" data-state="{s}" aria-pressed="false">{s.title()}</button>'
            for s in ["new", "learned", "revised", "mastered"]
        )
        sections.append(
            f'<section class="page" id="{p["id"]}" hidden>'
            f'<p class="eyebrow">{html.escape(p["group"])}</p>'
            f'<h1>{html.escape(p["title"])}</h1>'
            + (
                '<p class="tags">' + "".join(
                    f'<button type="button" class="tag-chip" data-tag="{html.escape(t, quote=True)}">{html.escape(t)}</button>'
                    for t in p["tags"]
                ) + "</p>" if p["tags"] else ""
            )
            + f'<div class="progress" data-page="{p["id"]}" role="group" aria-label="Progress for this page">{buttons}</div>'
            f'{p["body"]}'
            '<nav class="pager" aria-label="Page navigation"></nav>'
            "</section>"
        )

    # home: hero with overall progress, intro, and section cards
    cards = []
    for g in groups:
        cards.append(
            f'<a class="card" data-sec="{groups.index(g) + 1}" href="#{g["ids"][0]}">'
            f'<span class="card-num">{len(g["ids"])} pages</span>'
            f'<span class="card-title">{html.escape(g["name"])}</span>'
            f'<span class="card-blurb">{html.escape(g["blurb"])}</span></a>'
        )
    home_html = (
        '<header class="hero"><div class="wrap">'
        f'<p class="kicker">{html.escape(ALBUM_KICKER)}</p>'
        f'<h1>{html.escape(ALBUM_TITLE)}</h1>'
        f'<p class="blurb">{html.escape(ALBUM_HOME_BLURB)}</p>'
        '<div class="hero-meter"><div class="hero-bar"><i data-overall></i></div>'
        '<span data-overall-text></span></div>'
        '</div></header>'
        '<div class="sheet">'
        + home["body"]
        + '<h2>Sections</h2><div class="cards">' + "".join(cards) + "</div>"
        + "</div>"
    )

    tabs = []  # the album name in the toolbar is the link back to the overview
    for g in groups:
        short = GROUP_SHORT.get(g["key"], g["name"])
        tabs.append(f'<a href="#{g["ids"][0]}" data-group="{g["key"]}" class="tab">{html.escape(short)}</a>')

    data = {
        "order": [p["id"] for p in topic_pages],
        "titles": {p["id"]: p["title"] for p in pages},
        "text": {p["id"]: p["text"] for p in pages},
        "snippet": {p["id"]: p["snippet"] for p in pages},
        "tags": {p["id"]: p["tags"] for p in pages},
        "lgroup": {p["id"]: p["lgroup"] for p in topic_pages if p["lgroup"]},
        "lsub": {p["id"]: p["lsub"] for p in topic_pages if p["lsub"]},
        "group": {p["id"]: p["group_key"] for p in topic_pages},
        "groups": groups,
    }
    data_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

    doc = TEMPLATE
    doc = doc.replace("__ROOT_TOKENS__", root_tokens())
    doc = doc.replace("__TITLE__", html.escape(ALBUM_TITLE))
    doc = doc.replace("__MARK__", html.escape(ALBUM_MARK))
    doc = doc.replace("__STORAGE_KEY__", STORAGE_KEY)
    hub = (f'<a class="hub-link" href="{html.escape(HUB_URL, quote=True)}">&larr; {html.escape(HUB_LABEL)}</a>'
           if HUB_URL else "")
    doc = doc.replace("__HUB_LINK__", hub)
    doc = doc.replace("__TABS__", "".join(tabs))
    doc = doc.replace("__HOME__", home_html)
    doc = doc.replace("__SECTIONS__", "".join(sections))
    doc = doc.replace("__DATA__", data_json)
    OUT.write_text(doc, encoding="utf-8")
    print(f"wrote {OUT} ({len(doc):,} bytes, {len(topic_pages)} topic pages, {len(groups)} sections)")



# Colour system: one palette per section (index 0 = home). Each entry is
# (hero start, hero end, accent, soft tint) for light and dark themes.
PAL = {
    0: {"l": ("#3730a3", "#be185d", "#4338ca", "#e8e7ff"), "d": ("#1e1b4b", "#6b1d4a", "#a5b4fc", "#1e1d3f")},
    1: {"l": ("#1e40af", "#3b82f6", "#1d4ed8", "#e0e9ff"), "d": ("#13244f", "#1f3f7a", "#93c5fd", "#17264a")},
    2: {"l": ("#0f5e58", "#14b8a6", "#0f766e", "#d9f3ef"), "d": ("#0d3b38", "#13625a", "#5eead4", "#123331")},
    3: {"l": ("#5b21b6", "#a855f7", "#6d28d9", "#efe6ff"), "d": ("#2e1a5c", "#5b3a9c", "#c4b5fd", "#231a3d")},
    4: {"l": ("#92400e", "#f59e0b", "#b45309", "#fdf0d5"), "d": ("#4a2e0c", "#8a5a14", "#fcd34d", "#3a2a12")},
    5: {"l": ("#9d174d", "#ec4899", "#be185d", "#fde6f1"), "d": ("#4a1230", "#8a2259", "#f9a8d4", "#3a1a2b")},
    6: {"l": ("#166534", "#22c55e", "#15803d", "#dcf7e5"), "d": ("#123d24", "#1f6b3d", "#86efac", "#14301f")},
    7: {"l": ("#9a3412", "#f97316", "#c2410c", "#ffe9dc"), "d": ("#4a2010", "#8a3a18", "#fdba74", "#3a2115")},
}


def root_tokens():
    def pvars(mode):
        return "\n    ".join(
            f"--p{k}-a: {v[mode][0]}; --p{k}-b: {v[mode][1]}; --p{k}-acc: {v[mode][2]}; --p{k}-soft: {v[mode][3]};"
            for k, v in PAL.items()
        )

    dark_base = """--bg: #0d0f14; --surface: #161922; --panel: #1d212c; --fg: #e8eaf2; --muted: #a4a9b8;
    --faint: #6f7585; --rule: #2a2f3c; --accent: var(--p0-acc); --accent-soft: var(--p0-soft);
    --ink: #e8eaf2; --ink-fg: #0d0f14; --code-bg: #1b1f2a; --hero-fg: #f4f6fb;
    --hero-a: var(--p0-a); --hero-b: var(--p0-b); --shadow: none; color-scheme: dark;"""

    css = f"""
:root {{
    {pvars('l')}
    --bg: #f6f5fa; --surface: #ffffff; --panel: #efeef6; --fg: #1a1c24; --muted: #5b5f6e;
    --faint: #868a98; --rule: #e3e2ec; --accent: var(--p0-acc); --accent-soft: var(--p0-soft);
    --ink: #1a1c24; --ink-fg: #ffffff; --code-bg: #f3f2f8; --hero-fg: #ffffff;
    --hero-a: var(--p0-a); --hero-b: var(--p0-b);
    --radius: 14px; --shadow: 0 1px 2px rgba(20, 18, 40, .05), 0 4px 16px rgba(20, 18, 40, .06);
    color-scheme: light;
}}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    {pvars('d')}
    {dark_base}
  }}
}}
:root[data-theme="dark"] {{
    {pvars('d')}
    {dark_base}
}}
"""
    for k in sorted(k for k in PAL if k > 0):
        css += (
            f':root[data-sec="{k}"] {{ --hero-a: var(--p{k}-a); --hero-b: var(--p{k}-b); '
            f'--accent: var(--p{k}-acc); --accent-soft: var(--p{k}-soft); --ink: var(--p{k}-acc); }}\n'
            f'.card[data-sec="{k}"] .card-num {{ color: var(--p{k}-acc); background: var(--p{k}-soft); }}\n'
        )
    return css


TEMPLATE = r"""<meta name="claude:viewport-fit-sides" content="cover">
<title>__TITLE__</title>
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="favicon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;650;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>
__ROOT_TOKENS__

* { box-sizing: border-box; }
body {
  background: var(--bg); color: var(--fg); margin: 0;
  font: 16px/1.7 Inter, system-ui, -apple-system, "Segoe UI", sans-serif;
  -webkit-font-smoothing: antialiased;
}
.wrap { max-width: 1400px; margin: 0 auto; padding-left: max(20px, env(safe-area-inset-left, 0px)); padding-right: max(20px, env(safe-area-inset-right, 0px)); }

/* top bar */
.topbar {
  position: sticky; top: 0; z-index: 20; background: var(--surface); border-bottom: 1px solid var(--rule);
}
.topbar .wrap { display: flex; align-items: center; gap: 20px; min-height: 60px; flex-wrap: wrap; padding-top: 8px; padding-bottom: 8px; }
.brand { display: flex; align-items: center; gap: 10px; text-decoration: none; color: var(--fg); flex: none; }
.hub-link { font-size: 13px; color: var(--muted); text-decoration: none; white-space: nowrap; flex: none; padding: 6px 10px; margin-left: -10px; border-radius: 8px; }
.hub-link:hover { color: var(--fg); background: var(--panel); }
.mark {
  width: 32px; height: 32px; border-radius: 9px; background: var(--accent); color: var(--bg);
  display: grid; place-items: center; font: 600 12px/1 "JetBrains Mono", ui-monospace, monospace;
}
.brand-name { font-weight: 650; font-size: 15px; letter-spacing: -0.01em; }
.tabs { display: flex; gap: 2px; overflow-x: auto; min-width: 0; flex: 1 1 auto; scrollbar-width: none; }
.tabs::-webkit-scrollbar { display: none; }
.tab {
  padding: 8px 12px; border-radius: 9px; color: var(--muted); text-decoration: none; font-size: 14px;
  white-space: nowrap; font-weight: 500;
}
.tab:hover { color: var(--fg); background: var(--panel); }
.tab[aria-current="true"] { color: var(--accent); background: var(--accent-soft); font-weight: 600; }
.search { position: relative; flex: 0 1 240px; min-width: 160px; margin-left: auto; }
.search input {
  width: 100%; padding: 8px 40px 8px 12px; border-radius: 9px; border: 1px solid var(--rule);
  background: var(--bg); color: var(--fg); font: inherit; font-size: 14px;
}
.search input::placeholder { color: var(--faint); }
.search input:focus { border-color: var(--accent); }
.search kbd {
  position: absolute; right: 9px; top: 50%; transform: translateY(-50%); font: 11px "JetBrains Mono", monospace;
  color: var(--faint); border: 1px solid var(--rule); border-radius: 5px; padding: 1px 6px; background: var(--surface);
}

/* hero band */
.hero {
  background: linear-gradient(135deg, var(--hero-a), var(--hero-b)); color: var(--hero-fg);
  padding: 56px 0 130px;
}
.hero h1 { font-size: clamp(28px, 3.6vw, 40px); line-height: 1.15; letter-spacing: -0.02em; margin: 0 0 12px; font-weight: 700; text-wrap: balance; }
.kicker { font-size: 13px; font-weight: 600; letter-spacing: .02em; opacity: .85; margin: 0 0 10px; }
.blurb { font-size: 17px; max-width: 46rem; margin: 0 0 22px; opacity: .92; }
.hero-meter { display: flex; align-items: center; gap: 14px; font-size: 14px; max-width: 420px; }
.hero-bar { flex: 1; height: 8px; border-radius: 999px; background: rgba(255, 255, 255, .22); overflow: hidden; }
.hero-bar > i { display: block; height: 100%; width: 0; background: #ffffff; border-radius: inherit; transition: width .3s ease; }
.hero-meter span { white-space: nowrap; font-variant-numeric: tabular-nums; }

/* home sheet */
.sheet {
  max-width: 1400px; margin: -96px auto 0; background: var(--surface); border: 1px solid var(--rule);
  border-radius: var(--radius); box-shadow: var(--shadow); padding: 36px clamp(20px, 4vw, 48px) 56px;
  position: relative;
}
.sheet p { max-width: 46rem; }
.sheet h2 { font-size: 20px; margin: 36px 0 14px; letter-spacing: -0.01em; }
.sheet ul, .sheet ol { max-width: 46rem; padding-left: 22px; }
.sheet code { font: 0.88em "JetBrains Mono", ui-monospace, monospace; background: var(--code-bg); padding: 2px 6px; border-radius: 6px; border: 1px solid var(--rule); }
.sheet h3 { font-size: 12px; text-transform: uppercase; letter-spacing: .1em; color: var(--accent); margin: 28px 0 10px; }
.cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 14px; }
.card {
  display: flex; flex-direction: column; gap: 6px; padding: 18px; border-radius: var(--radius);
  border: 1px solid var(--rule); background: var(--bg); text-decoration: none; color: var(--fg); min-width: 0;
}
.card:hover { border-color: var(--accent); }
.card-num { font-size: 12px; color: var(--faint); font-variant-numeric: tabular-nums; }
.card-title { font-weight: 650; font-size: 16px; line-height: 1.3; }
.card-blurb { font-size: 14px; color: var(--muted); line-height: 1.5; }

/* course view: lesson cards on the left, page on the right */
#course { }
#course-hero .hero-inner { }
.course-grid {
  max-width: 1400px; margin: -96px auto 0; padding: 0 max(20px, env(safe-area-inset-left, 0px)) 80px;
  display: grid; grid-template-columns: 290px minmax(0, 1fr); gap: 28px; align-items: start;
}
.lessons {
  position: sticky; top: 84px; max-height: calc(100vh - 104px); overflow-y: auto; min-width: 0;
  background: var(--surface); border: 1px solid var(--rule); border-radius: var(--radius); box-shadow: var(--shadow);
}
.lesson {
  display: flex; gap: 14px; align-items: flex-start; padding: 16px 18px; text-decoration: none; color: var(--fg);
  border-bottom: 1px solid var(--rule);
}
.lesson:last-child { border-bottom: 0; }
.lesson:hover { background: var(--panel); }
.lesson[aria-current="page"] { background: var(--ink); color: var(--ink-fg); }
.lesson[aria-current="page"] .lsnip { color: var(--ink-fg); opacity: .75; }
.lesson[aria-current="page"] .lnum { color: var(--ink-fg); opacity: .6; }
.ltext { display: flex; flex-direction: column; min-width: 0; }
.lnum { font: 11.5px "JetBrains Mono", monospace; color: var(--faint); }
.ltitle { font-weight: 600; font-size: 15px; line-height: 1.35; overflow-wrap: anywhere; }
.lsnip {
  font-size: 13px; color: var(--muted); line-height: 1.5; margin-top: 4px;
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
}
.ring { width: 24px; height: 24px; flex: none; transform: rotate(-90deg); margin-top: 1px;
  --s-new: var(--faint); --s-learned: #f59e0b; --s-revised: #38bdf8; --s-mastered: #22c55e; }
.ring .track { fill: none; stroke: var(--rule); stroke-width: 2.6; }
.ring .arc { fill: none; stroke-width: 2.6; stroke-linecap: round; stroke: var(--s-new); }
.ring.s-learned .arc { stroke: var(--s-learned); }
.ring.s-revised .arc { stroke: var(--s-revised); }
.ring.s-mastered .arc { stroke: var(--s-mastered); }
/* group and sub-group headings in the lesson list (expand and collapse) */
.lhead {
  all: unset; box-sizing: border-box; width: 100%; cursor: pointer; display: flex; align-items: center; gap: 8px;
  padding: 11px 16px; background: var(--surface); border-bottom: 1px solid var(--rule);
  font-size: 11px; font-weight: 650; letter-spacing: .08em; text-transform: uppercase; color: var(--accent);
}
.lhead:focus-visible { outline: 2px solid var(--accent); outline-offset: -2px; }
.lhead .chev { width: 10px; text-align: center; color: var(--faint); transition: transform .15s ease; }
.lhead[aria-expanded="false"] .chev { transform: rotate(-90deg); }
.lhead-name { flex: 1; min-width: 0; }
.lhead-count { color: var(--faint); font-weight: 500; letter-spacing: 0; text-transform: none; font-size: 12px; }
.lhead-g + .lgroup-body { border-bottom: 1px solid var(--rule); }
.lhead-s {
  text-transform: none; letter-spacing: 0; font-size: 12.5px; font-weight: 600; color: var(--muted);
  padding: 9px 16px 9px 28px;
}
.lsub-body .lesson { padding-left: 28px; }
.lgroup-body[hidden], .lsub-body[hidden] { display: none; }
.lesson[aria-current="page"] .ring .track { stroke: rgba(127, 127, 127, .35); }

#stage { min-width: 0; }
#stage .page {
  max-width: none; background: var(--surface); border: 1px solid var(--rule); border-radius: var(--radius);
  box-shadow: var(--shadow); padding: 40px clamp(22px, 3.6vw, 48px) 32px;
}

/* page typography (shared by course and album pages) */
.page .eyebrow {
  display: inline-block; margin: 0 0 14px; padding: 4px 10px; border-radius: 999px;
  background: var(--accent-soft); color: var(--accent); font-size: 12px; font-weight: 600;
}
.page h1 { font-size: clamp(26px, 3vw, 34px); line-height: 1.18; letter-spacing: -0.02em; font-weight: 700; margin: 0 0 22px; text-wrap: balance; }
.page .tags { display: flex; flex-wrap: wrap; gap: 6px; margin: -10px 0 22px; }
.tag-chip {
  font: 12px Inter, system-ui, sans-serif; color: var(--muted); background: var(--panel);
  border: 1px solid var(--rule); border-radius: 999px; padding: 3px 10px; cursor: pointer;
}
.tag-chip:hover { color: var(--accent); border-color: var(--accent); }
.page h2 { font-size: 22px; margin: 40px 0 14px; }
.page h3 {
  font-size: 12px; text-transform: uppercase; letter-spacing: .1em; color: var(--accent); font-weight: 650;
  margin: 40px 0 12px; padding-bottom: 8px; border-bottom: 1px solid var(--rule);
}
.page h4 { font-size: 15px; margin: 24px 0 8px; font-weight: 600; }
.page p { margin: 0 0 16px; }
.page ul, .page ol { margin: 0 0 18px; padding-left: 22px; }
.page li { margin: 6px 0; }
.page li::marker { color: var(--faint); }
.page strong { font-weight: 650; }
.page a { color: var(--accent); text-underline-offset: 3px; }
.page code {
  font: 0.88em "JetBrains Mono", ui-monospace, Consolas, monospace; background: var(--code-bg);
  padding: 2px 6px; border-radius: 6px; border: 1px solid var(--rule); overflow-wrap: anywhere;
}
.codewrap { position: relative; margin: 14px 0 22px; }
.codewrap pre {
  background: var(--code-bg); border: 1px solid var(--rule); border-radius: 12px;
  padding: 18px 20px; overflow-x: auto; margin: 0; line-height: 1.6;
}
.codewrap pre code { background: none; border: 0; padding: 0; font-size: 13.5px; }
.copy {
  position: absolute; top: 10px; right: 10px; z-index: 1; padding: 4px 10px; border-radius: 7px;
  border: 1px solid var(--rule); background: var(--surface); color: var(--muted);
  font: 12px Inter, system-ui, sans-serif; cursor: pointer;
}
.copy:hover { color: var(--fg); border-color: var(--faint); }
.tablewrap { overflow-x: auto; margin: 14px 0 24px; border: 1px solid var(--rule); border-radius: 12px; }
.page table { border-collapse: collapse; width: 100%; font-size: 15px; }
.page th, .page td { text-align: left; padding: 13px 20px; border-bottom: 1px solid var(--rule); vertical-align: top; }
.page th {
  background: var(--panel); color: var(--muted); font-size: 11.5px; font-weight: 650;
  text-transform: uppercase; letter-spacing: .07em;
}
.page tr:last-child td { border-bottom: 0; }
details.answer {
  margin: 14px 0 22px; border-radius: 12px; background: var(--accent-soft); padding: 2px 18px 14px;
}
details.answer summary { cursor: pointer; color: var(--accent); font-weight: 600; padding: 10px 0; list-style: none; }
details.answer summary::-webkit-details-marker { display: none; }
details.answer summary::before { content: "+ "; font-family: "JetBrains Mono", monospace; }
details.answer[open] summary::before { content: "− "; }
details.answer p:last-child { margin-bottom: 0; }
details.answer summary:focus, details.answer summary:focus-visible { outline: none; text-decoration: underline; }

.progress {
  display: inline-flex; gap: 2px; padding: 4px; margin: 4px 0 8px; border-radius: 11px;
  background: var(--panel); border: 1px solid var(--rule); flex-wrap: wrap;
}
.progress button {
  font: 13.5px Inter, system-ui, sans-serif; background: transparent; border: 0; color: var(--muted);
  padding: 7px 14px; border-radius: 8px; cursor: pointer;
}
.progress button:hover { color: var(--fg); }
.progress button[aria-pressed="true"] {
  background: var(--surface); color: var(--fg); font-weight: 600; box-shadow: var(--shadow); border: 1px solid var(--rule);
}

.pager { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 56px; padding-top: 26px; border-top: 1px solid var(--rule); }
.pager a {
  display: flex; flex-direction: column; gap: 4px; padding: 14px 16px; border-radius: 12px;
  border: 1px solid var(--rule); background: var(--bg); text-decoration: none; color: var(--fg); min-width: 0;
}
.pager a:hover { border-color: var(--accent); }
.pager a:last-child:not(:first-child) { text-align: right; grid-column: 2; }
.pager a:only-child { grid-column: 1 / -1; }
.pager .plabel { font-size: 12px; color: var(--muted); }
.pager .ptitle { font-weight: 600; font-size: 15px; overflow-wrap: anywhere; }

a:focus-visible, button:focus-visible, input:focus-visible, summary:focus-visible {
  outline: 2px solid var(--accent); outline-offset: 2px;
}

#results { padding-top: 40px; padding-bottom: 80px; }
#results .kicker { color: var(--muted); opacity: 1; }
#results .cards { margin-top: 16px; }

@media (max-width: 900px) {
  .course-grid { grid-template-columns: minmax(0, 1fr); margin-top: -72px; gap: 20px; }
  .lessons { position: static; max-height: 44vh; }
  .search { flex: 1 1 100%; margin-left: 0; order: 3; }
  .search kbd { display: none; }
  .hero { padding-bottom: 110px; }
  .sheet { margin-top: -80px; }
}
@media (max-width: 560px) {
  .topbar .wrap { gap: 10px; }
  .page h1 { font-size: 26px; }
  .pager { grid-template-columns: 1fr; }
  .pager a:last-child:not(:first-child) { grid-column: 1; text-align: left; }
  #stage .page { padding: 28px 18px 24px; }
}
@media (prefers-reduced-motion: reduce) {
  .hero-bar > i { transition: none; }
}

/* colour */
body {
  background: radial-gradient(1100px 520px at 100% -8%, var(--accent-soft), transparent 62%), var(--bg);
  background-attachment: fixed;
}
.topbar::before {
  content: ""; position: absolute; left: 0; right: 0; top: 0; height: 3px;
  background: linear-gradient(90deg, var(--hero-a), var(--hero-b));
}
.mark { background: linear-gradient(135deg, var(--hero-a), var(--hero-b)); color: #ffffff; }
.hero {
  background: radial-gradient(circle at 88% 18%, rgba(255, 255, 255, .22), transparent 40%),
              linear-gradient(135deg, var(--hero-a), var(--hero-b));
}
.lesson[aria-current="page"] { background: var(--accent); color: var(--ink-fg); }
.lesson[aria-current="page"] .lnum, .lesson[aria-current="page"] .lsnip { color: var(--ink-fg); opacity: .8; }
.lesson[aria-current="page"] .ring .track { stroke: rgba(127, 127, 127, .35); }
.progress button[aria-pressed="true"] { color: var(--accent); }
.sheet h2 { color: var(--accent); }
.card-num {
  display: inline-block; width: fit-content; padding: 3px 10px; border-radius: 999px;
  font-size: 12px; font-weight: 600; background: var(--panel); color: var(--muted);
}
.card:hover { border-color: var(--accent); }
.tab[aria-current="true"] { color: var(--accent); background: var(--accent-soft); }
.search input:focus { border-color: var(--accent); }
.pager a:hover { border-color: var(--accent); }
</style>

<header class="topbar">
  <div class="wrap">
    __HUB_LINK__<a class="brand" href="#README"><span class="mark" aria-hidden="true">__MARK__</span><span class="brand-name">__TITLE__</span></a>
    <nav class="tabs" id="tabs" aria-label="Sections">__TABS__</nav>
    <label class="search">
      <span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Search pages</span>
      <input id="q" type="search" placeholder="Search pages" autocomplete="off">
      <kbd>/</kbd>
    </label>
  </div>
</header>

<main id="main">
  <div id="home" hidden>__HOME__</div>

  <div id="course" hidden>
    <header class="hero" id="course-hero"></header>
    <div class="course-grid">
      <aside class="lessons" id="lessons" aria-label="Pages in this section"></aside>
      <div id="stage"></div>
    </div>
  </div>

  <div id="results" hidden></div>
  <div id="holder" hidden>__SECTIONS__</div>
</main>

<script id="data" type="application/json">__DATA__</script>
<script>
(function () {
  var D = JSON.parse(document.getElementById("data").textContent);
  var KEY = "__STORAGE_KEY__";
  var STATES = ["new", "learned", "revised", "mastered"];
  var PCT = { "new": 0, learned: 25, revised: 75, mastered: 100 };

  var prog = {};
  try { prog = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { prog = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(prog)); } catch (e) {} }
  function stateOf(id) { return prog[id] || "new"; }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  var home = document.getElementById("home");
  var course = document.getElementById("course");
  var heroEl = document.getElementById("course-hero");
  var lessonsEl = document.getElementById("lessons");
  var stage = document.getElementById("stage");
  var holder = document.getElementById("holder");
  var results = document.getElementById("results");
  var q = document.getElementById("q");
  var tabs = document.querySelectorAll("#tabs a");

  var pages = {};
  document.querySelectorAll("section.page").forEach(function (s) { pages[s.id] = s; });
  var groups = D.groups;
  var cur = { id: "README", g: null };

  function groupObj(key) {
    for (var i = 0; i < groups.length; i++) if (groups[i].key === key) return groups[i];
    return null;
  }
  function ring(st) {
    var p = PCT[st] || 0;
    return '<svg class="ring s-' + st + '" viewBox="0 0 24 24" aria-hidden="true">' +
      '<circle class="track" cx="12" cy="12" r="9"/>' +
      '<circle class="arc" cx="12" cy="12" r="9" pathLength="100" stroke-dasharray="100" stroke-dashoffset="' +
      (100 - p) + '"/></svg>';
  }
  function countsFor(ids) {
    var c = { "new": 0, learned: 0, revised: 0, mastered: 0 };
    ids.forEach(function (id) { c[stateOf(id)]++; });
    return c;
  }

  function paintOverall() {
    var c = countsFor(D.order);
    var n = D.order.length || 1;
    var pct = Math.round((c.mastered / n) * 100);
    document.querySelectorAll("[data-overall]").forEach(function (el) { el.style.width = pct + "%"; });
    document.querySelectorAll("[data-overall-text]").forEach(function (el) {
      el.textContent = c.mastered + " of " + D.order.length + " pages mastered";
    });
  }

  function heroHTML(g, idx) {
    var c = countsFor(g.ids);
    var pct = g.ids.length ? Math.round((c.mastered / g.ids.length) * 100) : 0;
    return '<div class="wrap">' +
      '<p class="kicker">' + g.ids.length + " pages</p>" +
      "<h1>" + esc(g.name) + "</h1>" +
      '<p class="blurb">' + esc(g.blurb) + "</p>" +
      '<div class="hero-meter"><div class="hero-bar"><i style="width:' + pct + '%"></i></div>' +
      "<span>" + c.mastered + " of " + g.ids.length + " mastered</span></div></div>";
  }

  // Collapsible group headings in the lesson list. Only used when pages carry a Group line.
  var LKEY = KEY + "-lists";
  var lists = {};
  try { lists = JSON.parse(localStorage.getItem(LKEY) || "{}") || {}; } catch (e) { lists = {}; }
  function saveLists() { try { localStorage.setItem(LKEY, JSON.stringify(lists)); } catch (e) {} }
  var grouped = !!(D.lgroup && Object.keys(D.lgroup).length);

  function rowHTML(id, i, activeId) {
    var st = stateOf(id);
    return '<a class="lesson" href="#' + id + '" data-id="' + id + '"' +
      (id === activeId ? ' aria-current="page"' : "") + ">" +
      ring(st) +
      '<span class="ltext"><span class="lnum">' + String(i + 1).padStart(2, "0") + "</span>" +
      '<span class="ltitle">' + esc(D.titles[id]) + "</span>" +
      '<span class="lsnip">' + esc(D.snippet[id] || "") + "</span></span></a>";
  }
  function headHTML(key, label, count, open, level) {
    return '<button type="button" class="lhead ' + level + '" data-key="' + esc(key) + '" aria-expanded="' +
      (open ? "true" : "false") + '"><span class="chev" aria-hidden="true">\u25BE</span>' +
      '<span class="lhead-name">' + esc(label) + '</span>' +
      '<span class="lhead-count">' + count + (count === 1 ? " page" : " pages") + "</span></button>";
  }
  function lessonsHTML(g, activeId) {
    var items = g.ids.map(function (id, i) { return { id: id, html: rowHTML(id, i, activeId) }; });
    if (!grouped) return items.map(function (it) { return it.html; }).join("");

    // consecutive pages with the same Group (and Sub-group) form one block
    var tree = [];
    items.forEach(function (it) {
      var gName = D.lgroup[it.id] || "", sName = D.lsub[it.id] || "";
      var grp = tree[tree.length - 1];
      if (!grp || grp.name !== gName) { grp = { name: gName, items: [], subs: [] }; tree.push(grp); }
      if (!sName) { grp.items.push(it); return; }
      var sub = grp.subs[grp.subs.length - 1];
      if (!sub || sub.name !== sName) { sub = { name: sName, items: [] }; grp.subs.push(sub); }
      sub.items.push(it);
    });

    function holdsActive(list) {
      return list.some(function (it) { return it.id === activeId; });
    }
    function isOpen(key, list) {
      if (holdsActive(list)) return true;           // the open page is always visible
      return lists[key] !== false;
    }
    function rowsOf(list) { return list.map(function (it) { return it.html; }).join(""); }

    var out = [];
    tree.forEach(function (grp) {
      if (!grp.name) { out.push(rowsOf(grp.items)); return; }
      var all = grp.items.concat.apply(grp.items, grp.subs.map(function (s) { return s.items; }));
      var gKey = g.key + ":" + grp.name;
      var gOpen = isOpen(gKey, all);
      var count = all.length;
      out.push('<div class="lgroup">' + headHTML(gKey, grp.name, count, gOpen, "lhead-g") +
        '<div class="lgroup-body"' + (gOpen ? "" : " hidden") + ">");
      out.push(rowsOf(grp.items));
      grp.subs.forEach(function (s) {
        var sKey = gKey + ":" + s.name;
        var sOpen = isOpen(sKey, s.items);
        out.push('<div class="lsub">' + headHTML(sKey, s.name, s.items.length, sOpen, "lhead-s") +
          '<div class="lsub-body"' + (sOpen ? "" : " hidden") + ">" + rowsOf(s.items) + "</div></div>");
      });
      out.push("</div></div>");
    });
    return out.join("");
  }
  lessonsEl.addEventListener("click", function (e) {
    var head = e.target.closest ? e.target.closest(".lhead") : null;
    if (!head) return;
    e.preventDefault();
    var nowOpen = head.getAttribute("aria-expanded") === "true";
    lists[head.dataset.key] = !nowOpen;   // set to the opposite of what is shown
    saveLists();
    lessonsEl.innerHTML = lessonsHTML(cur.g, cur.id);
  });

  function setTabs(key) {
    tabs.forEach(function (a) {
      if (a.dataset.group === key) a.setAttribute("aria-current", "true");
      else a.removeAttribute("aria-current");
    });
  }

  function returnToHolder() {
    Array.prototype.slice.call(stage.children).forEach(function (c) {
      c.hidden = true;
      holder.appendChild(c);
    });
  }

  function pagerLink(id, label) {
    var a = document.createElement("a");
    a.href = "#" + id;
    var l = document.createElement("span");
    l.className = "plabel";
    l.textContent = label;
    var t = document.createElement("span");
    t.className = "ptitle";
    t.textContent = D.titles[id];
    a.appendChild(l);
    a.appendChild(t);
    return a;
  }

  function pagerFor(id) {
    var i = D.order.indexOf(id);
    var el = pages[id].querySelector(".pager");
    el.innerHTML = "";
    var prev = i > 0 ? D.order[i - 1] : null;
    var next = i === -1 ? D.order[0] : D.order[i + 1];
    if (prev) el.appendChild(pagerLink(prev, "Previous"));
    if (next) el.appendChild(pagerLink(next, "Next"));
  }

  function showHome() {
    returnToHolder();
    cur = { id: "README", g: null };
    delete document.documentElement.dataset.sec;
    home.hidden = false;
    course.hidden = true;
    results.hidden = true;
    setTabs("README");
    paintOverall();
  }

  function showCourse(id) {
    var g = groupObj(D.group[id]);
    var idx = groups.indexOf(g) + 1;
    returnToHolder();
    home.hidden = true;
    results.hidden = true;
    course.hidden = false;
    cur = { id: id, g: g };
    document.documentElement.dataset.sec = String(idx);
    heroEl.innerHTML = heroHTML(g, idx);
    lessonsEl.innerHTML = lessonsHTML(g, id);
    stage.appendChild(pages[id]);
    pages[id].hidden = false;
    pagerFor(id);
    setTabs(g.key);
    paintOverall();
    window.scrollTo(0, 0);
  }

  function refresh() {
    paintOverall();
    if (!course.hidden && cur.g) {
      heroEl.innerHTML = heroHTML(cur.g, groups.indexOf(cur.g) + 1);
      lessonsEl.innerHTML = lessonsHTML(cur.g, cur.id);
    }
    document.querySelectorAll(".progress").forEach(function (p) {
      var s = stateOf(p.dataset.page);
      p.querySelectorAll("button").forEach(function (b) {
        b.setAttribute("aria-pressed", String(b.dataset.state === s));
      });
    });
  }

  function route() {
    var id = "";
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (e) {}
    q.value = "";
    if (!id || id === "README" || !pages[id]) showHome();
    else showCourse(id);
    refresh();
  }

  function copy(text, btn) {
    function done(ok) {
      btn.textContent = ok ? "Copied" : "Select to copy";
      setTimeout(function () { btn.textContent = "Copy"; }, 1500);
    }
    try {
      navigator.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); });
    } catch (e) { done(false); }
  }

  document.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest(".progress button") : null;
    if (b) {
      prog[b.parentNode.dataset.page] = b.dataset.state;
      save();
      refresh();
      return;
    }
    var tg = e.target.closest ? e.target.closest(".tag-chip") : null;
    if (tg) {
      q.value = tg.dataset.tag;
      q.dispatchEvent(new Event("input"));
      return;
    }
    var c = e.target.closest ? e.target.closest(".copy") : null;
    if (c) copy(c.parentNode.querySelector("code").textContent, c);
  });

  q.addEventListener("input", function () {
    var raw = q.value.trim();
    var term = raw.toLowerCase();
    if (!term) {
      route();
      return;
    }
    var hits = D.order.filter(function (id) {
      return D.titles[id].toLowerCase().indexOf(term) !== -1 || D.text[id].indexOf(term) !== -1;
      // (D.text already includes the page's tags)
    });
    returnToHolder();
    home.hidden = true;
    course.hidden = true;
    results.hidden = false;
    setTabs("");
    results.innerHTML = '<div class="wrap"><p class="kicker">' + hits.length + " result" +
      (hits.length === 1 ? "" : "s") + " for “" + esc(raw) + "”</p><div class=\"cards\">" +
      hits.map(function (id) {
        var g = groupObj(D.group[id]);
        return '<a class="card" href="#' + id + '"><span class="card-num">' + esc(g ? g.name : "") +
          '</span><span class="card-title">' + esc(D.titles[id]) + '</span><span class="card-blurb">' +
          esc(D.snippet[id] || "") + "</span></a>";
      }).join("") + "</div></div>";
  });

  document.addEventListener("keydown", function (e) {
    var t = document.activeElement && document.activeElement.tagName;
    if (e.key === "/" && t !== "INPUT" && t !== "TEXTAREA") {
      e.preventDefault();
      q.focus();
    }
  });

  window.addEventListener("hashchange", route);
  paintOverall();
  route();
})();
</script>
"""


if __name__ == "__main__":
    build()
