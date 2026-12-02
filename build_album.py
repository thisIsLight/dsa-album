#!/usr/bin/env python3
"""Build DSA-Album.html from the Markdown pages in this folder.

Stdlib only. Run from anywhere:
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
            body, summary = [], "Answer"
            while i < n and not lines[i].strip().startswith("</details>"):
                raw = lines[i]
                sm = re.search(r"<summary>(.*?)</summary>", raw)
                if sm:
                    summary = sm.group(1)
                else:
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
        group = GROUP_NAMES.get(rel.split("/")[0], "Start") if "/" in rel else "Start"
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
            "group": group,
            "body": body,
            "text": plain,
            "is_home": rel == "README.md",
        })
    return pages


def build():
    pages = load_pages()
    topic_ids = [p["id"] for p in pages if not p["is_home"]]

    sections = []
    for p in pages:
        progress = ""
        if not p["is_home"]:
            buttons = "".join(
                f'<button type="button" data-state="{s}" aria-pressed="false">{s.title()}</button>'
                for s in ["new", "learned", "revised", "mastered"]
            )
            progress = f'<div class="progress" data-page="{p["id"]}" role="group" aria-label="Progress for this page">{buttons}</div>'
        sections.append(
            f'<section class="page" id="{p["id"]}" hidden>'
            f'<p class="eyebrow">{html.escape(p["group"])}</p>'
            f'<h1>{html.escape(p["title"])}</h1>'
            f"{progress}"
            f"{p['body']}"
            '<nav class="pager" aria-label="Page navigation"></nav>'
            "</section>"
        )

    # sidebar
    nav = ['<div class="group"><ul>']
    nav.append('<li><a href="#README" data-id="README"><span class="dot"></span>Home</a></li></ul></div>')
    current_group = None
    for p in pages:
        if p["is_home"]:
            continue
        if p["group"] != current_group:
            if current_group is not None:
                nav.append("</ul></div>")
            nav.append(f'<div class="group"><h2>{html.escape(p["group"])}</h2><ul>')
            current_group = p["group"]
        nav.append(
            f'<li><a href="#{p["id"]}" data-id="{p["id"]}"><span class="dot"></span>'
            f'{html.escape(p["title"])}</a></li>'
        )
    if current_group is not None:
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
    doc = doc.replace("__TOTAL__", str(len(topic_ids)))
    OUT.write_text(doc, encoding="utf-8")
    print(f"wrote {OUT} ({len(doc):,} bytes, {len(topic_ids)} topic pages)")


TEMPLATE = r"""<meta name="claude:viewport-fit-sides" content="cover">
<title>DSA Album</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>
:root {
  --bg: #fbfaf8; --panel: #f1f0ec; --fg: #1c1e22; --muted: #62676f; --rule: #e1dfd8;
  --accent: #1f5f7a; --code-bg: #edecE7;
  --s-new: #9aa0a8; --s-learned: #b7791f; --s-revised: #2b6cb0; --s-mastered: #2f855a;
  color-scheme: light;
}
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --bg: #15171b; --panel: #1d2026; --fg: #e6e8ec; --muted: #9aa1ab; --rule: #2a2e36;
    --accent: #7fb8d4; --code-bg: #1d2026;
    --s-new: #6b727c; --s-learned: #d9a24a; --s-revised: #6aa6e8; --s-mastered: #5cbf88;
    color-scheme: dark;
  }
}
:root[data-theme="dark"] {
  --bg: #15171b; --panel: #1d2026; --fg: #e6e8ec; --muted: #9aa1ab; --rule: #2a2e36;
  --accent: #7fb8d4; --code-bg: #1d2026;
  --s-new: #6b727c; --s-learned: #d9a24a; --s-revised: #6aa6e8; --s-mastered: #5cbf88;
  color-scheme: dark;
}
body {
  background: var(--bg); color: var(--fg); margin: 0;
  font: 15px/1.6 Inter, system-ui, -apple-system, "Segoe UI", sans-serif;
}
.app {
  display: grid; grid-template-columns: 270px minmax(0, 1fr); min-height: 100vh;
  padding-left: max(0px, env(safe-area-inset-left, 0px));
  padding-right: max(0px, env(safe-area-inset-right, 0px));
}
.side {
  position: sticky; top: 0; height: 100vh; overflow-y: auto; box-sizing: border-box;
  border-right: 1px solid var(--rule); padding: 20px 16px; min-width: 0;
  padding-left: max(16px, env(safe-area-inset-left, 0px));
}
.brand strong { font-size: 16px; display: block; }
.count { display: block; font-size: 12px; color: var(--muted); margin: 2px 0 12px; }
.search input {
  width: 100%; box-sizing: border-box; padding: 8px 10px; border-radius: 8px;
  border: 1px solid var(--rule); background: var(--bg); color: var(--fg); font: inherit;
}
.group h2 {
  font-size: 11px; text-transform: uppercase; letter-spacing: .08em; color: var(--muted);
  margin: 18px 0 6px; font-weight: 600;
}
.group ul, .pager ul { list-style: none; margin: 0; padding: 0; }
.group a {
  display: flex; align-items: center; gap: 8px; padding: 5px 8px; border-radius: 6px;
  color: var(--fg); text-decoration: none; font-size: 14px;
}
.group a:hover { background: var(--panel); }
.group a[aria-current="page"] { background: var(--panel); font-weight: 600; }
.dot { width: 8px; height: 8px; border-radius: 50%; background: var(--s-new); flex: none; }
a[data-state="learned"] .dot { background: var(--s-learned); }
a[data-state="revised"] .dot { background: var(--s-revised); }
a[data-state="mastered"] .dot { background: var(--s-mastered); }
main {
  min-width: 0; padding: 40px clamp(20px, 5vw, 56px) 64px; box-sizing: border-box;
  padding-right: max(20px, env(safe-area-inset-right, 0px));
}
.page { max-width: 72ch; }
.eyebrow {
  font-size: 12px; text-transform: uppercase; letter-spacing: .08em; color: var(--muted);
  margin: 0 0 4px;
}
h1 { font-size: 28px; line-height: 1.2; letter-spacing: -0.01em; margin: 0 0 14px; text-wrap: balance; }
h2 { font-size: 20px; margin: 32px 0 10px; }
h3 { font-size: 15px; margin: 26px 0 8px; font-weight: 600; text-wrap: balance; }
h4 { font-size: 14px; margin: 20px 0 6px; font-weight: 600; }
p, ul, ol { margin: 0 0 14px; }
li { margin: 4px 0; }
code {
  font: 13px "JetBrains Mono", ui-monospace, Consolas, monospace; background: var(--code-bg);
  padding: 1px 5px; border-radius: 4px;
}
.codewrap { position: relative; margin: 12px 0 18px; }
.codewrap pre {
  background: var(--code-bg); padding: 14px 16px; border-radius: 8px; overflow-x: auto; margin: 0;
}
.codewrap pre code { background: none; padding: 0; font-size: 13px; line-height: 1.5; }
.copy {
  position: absolute; top: 8px; right: 8px; font: 12px Inter, system-ui, sans-serif; padding: 3px 8px;
  border: 1px solid var(--rule); background: var(--bg); color: var(--muted); border-radius: 6px; cursor: pointer;
}
.tablewrap { overflow-x: auto; margin: 12px 0 18px; border: 1px solid var(--rule); border-radius: 8px; }
table { border-collapse: collapse; width: 100%; font-size: 14px; }
th, td { text-align: left; padding: 8px 12px; border-bottom: 1px solid var(--rule); vertical-align: top; }
th {
  background: var(--panel); color: var(--muted); font-size: 12px; font-weight: 600;
  text-transform: uppercase; letter-spacing: .04em;
}
tr:last-child td { border-bottom: 0; }
details.answer { border-left: 2px solid var(--accent); padding: 2px 0 2px 14px; margin: 12px 0 18px; }
details.answer summary { cursor: pointer; color: var(--accent); font-weight: 600; margin-bottom: 6px; }
.progress {
  display: inline-flex; border: 1px solid var(--rule); border-radius: 999px; padding: 3px;
  margin: 6px 0 4px; flex-wrap: wrap;
}
.progress button {
  font: 13px Inter, system-ui, sans-serif; background: transparent; border: 0; color: var(--muted);
  padding: 6px 12px; border-radius: 999px; cursor: pointer;
}
.progress button[aria-pressed="true"] { background: var(--fg); color: var(--bg); }
.pager {
  display: flex; justify-content: space-between; gap: 12px; margin-top: 48px; padding-top: 20px;
  border-top: 1px solid var(--rule); flex-wrap: wrap;
}
.pager a {
  color: var(--fg); text-decoration: none; border: 1px solid var(--rule); border-radius: 8px;
  padding: 10px 14px; font-size: 14px; max-width: 100%; box-sizing: border-box;
}
.pager a:hover { border-color: var(--accent); }
a:focus-visible, button:focus-visible, input:focus-visible, summary:focus-visible {
  outline: 2px solid var(--accent); outline-offset: 2px;
}
a { color: var(--accent); }
.group a { color: var(--fg); }
.pager a { color: var(--fg); }
@media (max-width: 760px) {
  .app { grid-template-columns: minmax(0, 1fr); }
  .side { position: static; height: auto; max-height: 40vh; border-right: 0; border-bottom: 1px solid var(--rule); }
  main { padding-top: 24px; }
}
</style>

<div class="app">
  <aside class="side">
    <div class="brand"><strong>DSA Album</strong><span class="count" id="summary"></span></div>
    <label class="search"><span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">Search pages</span>
      <input id="q" type="search" placeholder="Search pages" autocomplete="off"></label>
    <nav id="nav" aria-label="Pages">__NAV__</nav>
  </aside>
  <main id="main">__SECTIONS__</main>
</div>

<script id="data" type="application/json">__DATA__</script>
<script>
(function () {
  var DATA = JSON.parse(document.getElementById("data").textContent);
  var KEY = "dsa-album-progress";
  var prog = {};
  try { prog = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { prog = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(prog)); } catch (e) {} }
  function stateOf(id) { return prog[id] || "new"; }

  var order = DATA.order;
  var pages = {};
  document.querySelectorAll("section.page").forEach(function (s) { pages[s.id] = s; });
  var links = document.querySelectorAll("#nav a[data-id]");

  function paint() {
    var counts = { "new": 0, learned: 0, revised: 0, mastered: 0 };
    order.forEach(function (id) { counts[stateOf(id)]++; });
    document.getElementById("summary").textContent =
      counts.mastered + " mastered · " + counts.revised + " revised · " +
      counts.learned + " learned · " + counts["new"] + " new (of " + order.length + ")";
    links.forEach(function (a) { a.dataset.state = stateOf(a.dataset.id); });
    document.querySelectorAll(".progress").forEach(function (p) {
      var s = stateOf(p.dataset.page);
      p.querySelectorAll("button").forEach(function (b) {
        b.setAttribute("aria-pressed", String(b.dataset.state === s));
      });
    });
  }

  function pager(id) {
    var i = order.indexOf(id);
    var el = pages[id].querySelector(".pager");
    el.innerHTML = "";
    var prev = i > 0 ? order[i - 1] : null;
    var next = i === -1 ? order[0] : order[i + 1];
    if (prev) el.appendChild(link(prev, "← " + DATA.titles[prev]));
    if (next) el.appendChild(link(next, DATA.titles[next] + " →"));
  }
  function link(id, text) {
    var a = document.createElement("a");
    a.href = "#" + id;
    a.textContent = text;
    return a;
  }

  function show(id) {
    if (!pages[id]) id = "README";
    Object.keys(pages).forEach(function (k) { pages[k].hidden = (k !== id); });
    links.forEach(function (a) {
      if (a.dataset.id === id) a.setAttribute("aria-current", "page");
      else a.removeAttribute("aria-current");
    });
    pager(id);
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

  var q = document.getElementById("q");
  q.addEventListener("input", function () {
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
  });

  window.addEventListener("hashchange", route);
  paint();
  route();
})();
</script>
"""


if __name__ == "__main__":
    build()
