#!/usr/bin/env python3
"""Build index.html (the DSA album) from the Markdown pages in this folder.

Stdlib only. Run from this folder:
    python -I build_album.py

Markdown stays the source of truth. Re-run this script after any page changes.
"""
import html
import json
import os
import pathlib
import posixpath
import re

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "index.html"

GROUP_NAMES = {
    "1-java-toolkit": "1 · Java toolkit",
    "2-data-structures": "2 · Data structures",
    "3-algorithms": "3 · Algorithms and patterns",
    "4-pattern-cheatsheet": "4 · Pattern cheat sheet",
    "5-interview-mechanics": "5 · Interview mechanics",
    "6-lld-patterns": "6 · Low-level design",
    "7-problem-bank": "7 · Problem bank",
}

GROUP_BLURBS = {
    "1-java-toolkit": "The operations and syntax behind every collection and utility you use in a solution.",
    "2-data-structures": "How each structure is stored, accessed and changed, and what it is good for.",
    "3-algorithms": "Techniques grouped by the objective a problem asks for, with recognition cues.",
    "4-pattern-cheatsheet": "A lookup from problem signal to technique. Start here on any new problem.",
    "5-interview-mechanics": "Complexity tables, constraint mapping and the talk-through script.",
    "6-lld-patterns": "Design prompts with Java skeletons: caches, limiters, iterators and stores.",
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
            i += 1
            body = []
            while i < n and not lines[i].strip().startswith("</details>"):
                raw = lines[i]
                if "<summary>" not in raw:
                    body.append(raw)
                i += 1
            i += 1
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
        lines = [
            ln for ln in p.read_text(encoding="utf-8").splitlines()
            if not ln.startswith("Status:")
        ]
        title = "DSA Album"
        for idx, ln in enumerate(lines):
            if ln.startswith("# "):
                title = ln[2:].strip()
                del lines[idx]
                break
        body = render_blocks(lines, cur_dir)
        plain = re.sub(r"<[^>]+>", " ", body)
        plain = html.unescape(re.sub(r"\s+", " ", plain)).lower()
        pages.append({
            "id": "README" if rel == "README.md" else page_id(rel),
            "title": title,
            "group_key": group_key,
            "group": group,
            "body": body,
            "text": plain,
            "is_home": rel == "README.md",
        })
    return pages


def home_cards(pages):
    """Cards for the home page: one per section, linking to its first page."""
    cards = []
    for key, name in GROUP_NAMES.items():
        members = [p for p in pages if p["group_key"] == key]
        if not members:
            continue
        count = len(members)
        cards.append(
            f'<a class="card" href="#{members[0]["id"]}">'
            f'<span class="card-num">{count} pages</span>'
            f'<span class="card-title">{html.escape(name)}</span>'
            f'<span class="card-blurb">{html.escape(GROUP_BLURBS.get(key, ""))}</span>'
            "</a>"
        )
    return '<div class="cards">' + "".join(cards) + "</div>"


def build():
    pages = load_pages()
    topic_pages = [p for p in pages if not p["is_home"]]
    topic_ids = [p["id"] for p in topic_pages]

    sections = []
    for p in pages:
        progress = ""
        body = p["body"]
        if p["is_home"]:
            body += home_cards(pages)
        else:
            buttons = "".join(
                f'<button type="button" data-state="{s}" aria-pressed="false">{s.title()}</button>'
                for s in ["new", "learned", "revised", "mastered"]
            )
            progress = (
                f'<div class="progress" data-page="{p["id"]}" role="group" '
                f'aria-label="Progress for this page">{buttons}</div>'
            )
        sections.append(
            f'<section class="page" id="{p["id"]}" hidden>'
            f'<p class="eyebrow">{html.escape(p["group"])}</p>'
            f'<h1>{html.escape(p["title"])}</h1>'
            f"{progress}"
            f"{body}"
            '<nav class="pager" aria-label="Page navigation"></nav>'
            "</section>"
        )

    # sidebar
    nav = ['<div class="group group-home"><ul>']
    nav.append('<li><a href="#README" data-id="README"><span class="dot"></span>Home</a></li></ul></div>')
    current_key = None
    for p in topic_pages:
        if p["group_key"] != current_key:
            if current_key is not None:
                nav.append("</ul></div>")
            count = sum(1 for q in topic_pages if q["group_key"] == p["group_key"])
            nav.append(
                f'<div class="group"><h2><span>{html.escape(p["group"])}</span>'
                f'<span class="gcount">{count}</span></h2><ul>'
            )
            current_key = p["group_key"]
        nav.append(
            f'<li><a href="#{p["id"]}" data-id="{p["id"]}"><span class="dot"></span>'
            f'<span class="ntitle">{html.escape(p["title"])}</span></a></li>'
        )
    if current_key is not None:
        nav.append("</ul></div>")

    data = {
        "order": topic_ids,
        "titles": {p["id"]: p["title"] for p in pages},
        "text": {p["id"]: p["text"] for p in pages},
    }
    data_json = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")

    doc = TEMPLATE
    doc = doc.replace("__NAV__", "".join(nav))
    doc = doc.replace("__SECTIONS__", "".join(sections))
    doc = doc.replace("__DATA__", data_json)
    OUT.write_text(doc, encoding="utf-8")
    print(f"wrote {OUT} ({len(doc):,} bytes, {len(topic_ids)} topic pages)")


TEMPLATE = r"""<meta name="claude:viewport-fit-sides" content="cover">
<title>DSA Album</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;650;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>
:root {
  --bg: #f7f7f5; --surface: #ffffff; --panel: #f0f1ee; --fg: #1a1c20; --muted: #5d636c;
  --faint: #868c95; --rule: #e4e5e1; --accent: #2a5d72; --accent-soft: #e5eff3;
  --code-bg: #f3f4f1; --s-new: #b4b9c1; --s-learned: #c48b2c; --s-revised: #2f6fb0; --s-mastered: #2d8a5a;
  --radius: 12px; --shadow: 0 1px 2px rgba(16, 18, 22, .05), 0 2px 8px rgba(16, 18, 22, .04);
  color-scheme: light;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #0f1114; --surface: #161a1f; --panel: #1c2128; --fg: #e7e9ec; --muted: #a2a8b1;
    --faint: #6f7680; --rule: #262c34; --accent: #8fc6dd; --accent-soft: #1a2c35;
    --code-bg: #1b2027; --s-new: #5f6670; --s-learned: #d9a04a; --s-revised: #6aa8e6; --s-mastered: #5fc08c;
    --shadow: none; color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --bg: #0f1114; --surface: #161a1f; --panel: #1c2128; --fg: #e7e9ec; --muted: #a2a8b1;
  --faint: #6f7680; --rule: #262c34; --accent: #8fc6dd; --accent-soft: #1a2c35;
  --code-bg: #1b2027; --s-new: #5f6670; --s-learned: #d9a04a; --s-revised: #6aa8e6; --s-mastered: #5fc08c;
  --shadow: none; color-scheme: dark;
}

* { box-sizing: border-box; }
body {
  background: var(--bg); color: var(--fg); margin: 0;
  font: 16px/1.7 Inter, system-ui, -apple-system, "Segoe UI", sans-serif;
  -webkit-font-smoothing: antialiased;
}
.app {
  display: grid; grid-template-columns: 296px minmax(0, 1fr); min-height: 100vh;
  padding-left: max(0px, env(safe-area-inset-left, 0px));
  padding-right: max(0px, env(safe-area-inset-right, 0px));
}

/* sidebar */
.side {
  position: sticky; top: 0; height: 100vh; overflow-y: auto; min-width: 0;
  background: var(--surface); border-right: 1px solid var(--rule);
  padding: 24px 16px 32px; padding-left: max(16px, env(safe-area-inset-left, 0px));
}
.brand { display: flex; align-items: center; gap: 12px; padding: 0 8px; margin-bottom: 22px; }
.mark {
  width: 36px; height: 36px; border-radius: 9px; background: var(--accent); color: var(--bg);
  display: grid; place-items: center; font: 600 13px/1 "JetBrains Mono", ui-monospace, monospace; flex: none;
}
.brand-text strong { display: block; font-size: 15px; font-weight: 650; letter-spacing: -0.01em; }
.brand-text span { font-size: 12.5px; color: var(--muted); }

.meter { padding: 14px 14px 16px; border: 1px solid var(--rule); border-radius: var(--radius); margin: 0 4px 18px; background: var(--bg); }
.meter-top { display: flex; justify-content: space-between; align-items: baseline; font-size: 12.5px; color: var(--muted); margin-bottom: 8px; }
.meter-top strong { color: var(--fg); font-size: 14px; font-weight: 650; font-variant-numeric: tabular-nums; }
.bar { height: 6px; border-radius: 999px; background: var(--panel); overflow: hidden; }
.bar > i { display: block; height: 100%; width: 0; background: var(--s-mastered); border-radius: inherit; transition: width .3s ease; }
.meter-legend { display: flex; flex-wrap: wrap; gap: 4px 12px; margin-top: 10px; font-size: 12px; color: var(--muted); font-variant-numeric: tabular-nums; }
.meter-legend span { display: inline-flex; align-items: center; gap: 5px; }

.search { position: relative; margin: 0 4px 10px; }
.search input {
  width: 100%; padding: 9px 40px 9px 12px; border-radius: 9px; border: 1px solid var(--rule);
  background: var(--bg); color: var(--fg); font: inherit; font-size: 14px;
}
.search input::placeholder { color: var(--faint); }
.search kbd {
  position: absolute; right: 10px; top: 50%; transform: translateY(-50%);
  font: 11px "JetBrains Mono", ui-monospace, monospace; color: var(--faint);
  border: 1px solid var(--rule); border-radius: 5px; padding: 1px 6px; background: var(--surface);
}
.search input:focus { border-color: var(--accent); }

.group { margin-top: 20px; }
.group h2 {
  display: flex; justify-content: space-between; align-items: center; margin: 0 8px 6px;
  font-size: 11.5px; text-transform: uppercase; letter-spacing: .09em; color: var(--muted); font-weight: 650;
}
.gcount { font-variant-numeric: tabular-nums; color: var(--faint); font-weight: 500; }
.group ul, .pager { list-style: none; margin: 0; padding: 0; }
.group a {
  display: flex; align-items: center; gap: 10px; padding: 6px 10px; border-radius: 8px;
  color: var(--fg); text-decoration: none; font-size: 14px; line-height: 1.35;
}
.group a:hover { background: var(--panel); }
.group a[aria-current="page"] { background: var(--accent-soft); color: var(--accent); font-weight: 600; }
.ntitle { min-width: 0; overflow-wrap: anywhere; }
.dot { width: 7px; height: 7px; border-radius: 50%; background: var(--s-new); flex: none; }
a[data-state="learned"] .dot { background: var(--s-learned); }
a[data-state="revised"] .dot { background: var(--s-revised); }
a[data-state="mastered"] .dot { background: var(--s-mastered); }
.group-home { margin-top: 4px; }

.menu-btn {
  display: none; width: 100%; margin-bottom: 12px; padding: 10px 14px; border-radius: 10px;
  border: 1px solid var(--rule); background: var(--surface); color: var(--fg); font: inherit; font-size: 14px; cursor: pointer;
}

/* main */
main { min-width: 0; padding: 56px clamp(24px, 5vw, 64px) 96px; }
.page { max-width: 46rem; }
.eyebrow {
  display: inline-block; margin: 0 0 14px; padding: 4px 10px; border-radius: 999px;
  background: var(--accent-soft); color: var(--accent); font-size: 12px; font-weight: 600; letter-spacing: .02em;
}
h1 {
  font-size: clamp(28px, 3.4vw, 36px); line-height: 1.15; letter-spacing: -0.02em; font-weight: 700;
  margin: 0 0 22px; text-wrap: balance;
}
h2 { font-size: 22px; letter-spacing: -0.01em; margin: 44px 0 14px; padding-top: 4px; }
h3 {
  font-size: 12px; text-transform: uppercase; letter-spacing: .1em; color: var(--accent);
  font-weight: 650; margin: 40px 0 12px; padding-bottom: 8px; border-bottom: 1px solid var(--rule);
}
h4 { font-size: 15px; margin: 24px 0 8px; font-weight: 600; }
p { margin: 0 0 16px; color: var(--fg); }
ul, ol { margin: 0 0 18px; padding-left: 22px; }
li { margin: 6px 0; padding-left: 2px; }
li::marker { color: var(--faint); }
strong { font-weight: 650; }
a { color: var(--accent); text-underline-offset: 3px; }

code {
  font: 0.88em "JetBrains Mono", ui-monospace, Consolas, monospace;
  background: var(--code-bg); color: var(--fg); padding: 2px 6px; border-radius: 6px; border: 1px solid var(--rule);
  overflow-wrap: anywhere;
}
.codewrap { position: relative; margin: 14px 0 22px; }
.codewrap pre {
  background: var(--code-bg); border: 1px solid var(--rule); border-radius: var(--radius);
  padding: 18px 20px; overflow-x: auto; margin: 0; line-height: 1.6;
}
.codewrap pre code { background: none; border: 0; padding: 0; font-size: 13.5px; color: var(--fg); }
.copy {
  position: absolute; top: 10px; right: 10px; z-index: 1; padding: 4px 10px; border-radius: 7px;
  border: 1px solid var(--rule); background: var(--surface); color: var(--muted);
  font: 12px Inter, system-ui, sans-serif; cursor: pointer; opacity: .9;
}
.copy:hover { color: var(--fg); border-color: var(--faint); }

.tablewrap {
  overflow-x: auto; margin: 14px 0 24px; border: 1px solid var(--rule); border-radius: var(--radius);
  background: var(--surface); box-shadow: var(--shadow);
}
table { border-collapse: collapse; width: 100%; font-size: 14.5px; }
th, td { text-align: left; padding: 10px 14px; border-bottom: 1px solid var(--rule); vertical-align: top; }
th {
  background: var(--panel); color: var(--muted); font-size: 11.5px; font-weight: 650;
  text-transform: uppercase; letter-spacing: .07em;
}
tbody tr:hover td { background: var(--panel); }
tr:last-child td { border-bottom: 0; }

details.answer {
  margin: 14px 0 22px; border-radius: var(--radius); background: var(--accent-soft);
  padding: 2px 18px 14px; border: 1px solid transparent;
}
details.answer summary {
  cursor: pointer; color: var(--accent); font-weight: 600; padding: 10px 0; list-style: none;
}
details.answer summary::-webkit-details-marker { display: none; }
details.answer summary::before { content: "+ "; font-family: "JetBrains Mono", monospace; }
details.answer[open] summary::before { content: "− "; }
details.answer p:last-child { margin-bottom: 0; }

.progress {
  display: inline-flex; gap: 2px; padding: 4px; margin: 4px 0 6px; border-radius: 11px;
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

.pager {
  display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 64px; padding-top: 28px;
  border-top: 1px solid var(--rule);
}
.pager a {
  display: flex; flex-direction: column; gap: 4px; padding: 14px 16px; border-radius: var(--radius);
  border: 1px solid var(--rule); background: var(--surface); text-decoration: none; color: var(--fg);
  box-shadow: var(--shadow); min-width: 0;
}
.pager a:hover { border-color: var(--accent); }
.pager a:last-child:not(:first-child) { text-align: right; grid-column: 2; }
.pager a:only-child { grid-column: 1 / -1; }
.pager .plabel { font-size: 12px; color: var(--muted); }
.pager .ptitle { font-weight: 600; font-size: 15px; overflow-wrap: anywhere; }

/* home cards */
.cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 14px; margin: 32px 0 8px; }
.card {
  display: flex; flex-direction: column; gap: 6px; padding: 18px; border-radius: var(--radius);
  border: 1px solid var(--rule); background: var(--surface); box-shadow: var(--shadow);
  text-decoration: none; color: var(--fg); min-width: 0;
}
.card:hover { border-color: var(--accent); }
.card-num { font-size: 12px; color: var(--faint); font-variant-numeric: tabular-nums; }
.card-title { font-weight: 650; font-size: 16px; line-height: 1.3; }
.card-blurb { font-size: 14px; color: var(--muted); line-height: 1.5; }

a:focus-visible, button:focus-visible, input:focus-visible, summary:focus-visible {
  outline: 2px solid var(--accent); outline-offset: 2px;
}

@media (max-width: 860px) {
  .app { grid-template-columns: minmax(0, 1fr); }
  .side { position: static; height: auto; border-right: 0; border-bottom: 1px solid var(--rule); padding-top: 16px; }
  .menu-btn { display: block; }
  .side .meter, .side .search, .side .group, .side .brand { display: none; }
  .side[data-open="true"] .meter,
  .side[data-open="true"] .search,
  .side[data-open="true"] .group,
  .side[data-open="true"] .brand { display: block; }
  .side[data-open="true"] .group { display: block; }
  .side[data-open="true"] .brand { display: flex; }
  .search kbd { display: none; }
  main { padding: 32px 18px 72px; }
  .pager { grid-template-columns: 1fr; }
  .pager a:last-child:not(:first-child) { grid-column: 1; text-align: left; }
}
@media (prefers-reduced-motion: reduce) {
  .bar > i { transition: none; }
}
</style>

<div class="app">
  <aside class="side" id="side">
    <button class="menu-btn" id="menu" type="button" aria-expanded="false" aria-controls="side">Browse pages</button>
    <div class="brand">
      <span class="mark" aria-hidden="true">DSA</span>
      <div class="brand-text"><strong>DSA Album</strong><span>SSE interview reference</span></div>
    </div>
    <div class="meter" aria-live="polite">
      <div class="meter-top"><span>Progress</span><strong id="pct">0%</strong></div>
      <div class="bar" aria-hidden="true"><i id="bar"></i></div>
      <div class="meter-legend" id="legend"></div>
    </div>
    <label class="search">
      <span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Search pages</span>
      <input id="q" type="search" placeholder="Search pages" autocomplete="off">
      <kbd>/</kbd>
    </label>
    <nav id="nav" aria-label="Pages">__NAV__</nav>
  </aside>
  <main id="main">__SECTIONS__</main>
</div>

<script id="data" type="application/json">__DATA__</script>
<script>
(function () {
  var DATA = JSON.parse(document.getElementById("data").textContent);
  var KEY = "dsa-album-progress";
  var STATES = ["new", "learned", "revised", "mastered"];
  var LABEL = { "new": "New", learned: "Learned", revised: "Revised", mastered: "Mastered" };
  var COLOR = { "new": "var(--s-new)", learned: "var(--s-learned)", revised: "var(--s-revised)", mastered: "var(--s-mastered)" };

  var prog = {};
  try { prog = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { prog = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(prog)); } catch (e) {} }
  function stateOf(id) { return prog[id] || "new"; }

  var order = DATA.order;
  var pages = {};
  document.querySelectorAll("section.page").forEach(function (s) { pages[s.id] = s; });
  var links = document.querySelectorAll("#nav a[data-id]");
  var side = document.getElementById("side");

  function paint() {
    var counts = { "new": 0, learned: 0, revised: 0, mastered: 0 };
    order.forEach(function (id) { counts[stateOf(id)]++; });
    var total = order.length || 1;
    var pct = Math.round((counts.mastered / total) * 100);
    document.getElementById("pct").textContent = pct + "%";
    document.getElementById("bar").style.width = (counts.mastered / total * 100) + "%";
    document.getElementById("legend").innerHTML = STATES.map(function (s) {
      return '<span><i class="dot" style="display:inline-block;width:7px;height:7px;border-radius:50%;background:' +
        COLOR[s] + '"></i>' + LABEL[s] + " " + counts[s] + "</span>";
    }).join("");
    links.forEach(function (a) { a.dataset.state = stateOf(a.dataset.id); });
    document.querySelectorAll(".progress").forEach(function (p) {
      var s = stateOf(p.dataset.page);
      p.querySelectorAll("button").forEach(function (b) {
        b.setAttribute("aria-pressed", String(b.dataset.state === s));
      });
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
    t.textContent = DATA.titles[id];
    a.appendChild(l);
    a.appendChild(t);
    return a;
  }

  function pager(id) {
    var i = order.indexOf(id);
    var el = pages[id].querySelector(".pager");
    el.innerHTML = "";
    var prev = i > 0 ? order[i - 1] : null;
    var next = i === -1 ? order[0] : order[i + 1];
    if (prev) el.appendChild(pagerLink(prev, "Previous"));
    if (next) el.appendChild(pagerLink(next, "Next"));
  }

  function show(id) {
    if (!pages[id]) id = "README";
    Object.keys(pages).forEach(function (k) { pages[k].hidden = (k !== id); });
    links.forEach(function (a) {
      if (a.dataset.id === id) a.setAttribute("aria-current", "page");
      else a.removeAttribute("aria-current");
    });
    pager(id);
    side.dataset.open = "false";
    document.getElementById("menu").setAttribute("aria-expanded", "false");
    window.scrollTo(0, 0);
  }

  function route() {
    var id = "";
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (e) {}
    show(id || "README");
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
      paint();
      return;
    }
    var c = e.target.closest ? e.target.closest(".copy") : null;
    if (c) copy(c.parentNode.querySelector("code").textContent, c);
  });

  var menu = document.getElementById("menu");
  menu.addEventListener("click", function () {
    var open = side.dataset.open !== "true";
    side.dataset.open = String(open);
    menu.setAttribute("aria-expanded", String(open));
  });

  var q = document.getElementById("q");
  function filter() {
    var term = q.value.trim().toLowerCase();
    document.querySelectorAll("#nav .group").forEach(function (g) {
      var any = false;
      g.querySelectorAll("li").forEach(function (li) {
        var id = li.querySelector("a").dataset.id;
        var hit = !term || DATA.titles[id].toLowerCase().indexOf(term) !== -1 ||
                  DATA.text[id].indexOf(term) !== -1;
        li.hidden = !hit;
        if (hit) any = true;
      });
      g.hidden = !any;
    });
  }
  q.addEventListener("input", filter);
  document.addEventListener("keydown", function (e) {
    if (e.key === "/" && document.activeElement !== q && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)) {
      e.preventDefault();
      q.focus();
    }
  });

  window.addEventListener("hashchange", route);
  paint();
  route();
})();
</script>
"""


if __name__ == "__main__":
    build()
