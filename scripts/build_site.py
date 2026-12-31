#!/usr/bin/env python3
"""Build a static GitHub Pages blog site in _site/ for all concepts and categories."""

import html
import json
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"


def md_inline(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    return escaped


def md_to_html(md_text: str) -> str:
    lines = md_text.splitlines()
    out: list[str] = []
    in_ul = False
    in_ol = False
    in_quote = False
    in_code = False

    def close_lists() -> None:
        nonlocal in_ul, in_ol, in_quote
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False
        if in_quote:
            out.append("</blockquote>")
            in_quote = False

    for line in lines:
        s = line.strip()
        if s.startswith("```"):
            close_lists()
            if not in_code:
                out.append("<pre><code>")
                in_code = True
            else:
                out.append("</code></pre>")
                in_code = False
            continue
        if in_code:
            out.append(html.escape(line))
            continue

        if not s:
            close_lists()
            continue

        if s.startswith("#### "):
            close_lists()
            out.append(f"<h4>{md_inline(s[5:])}</h4>")
        elif s.startswith("### "):
            close_lists()
            out.append(f"<h3>{md_inline(s[4:])}</h3>")
        elif s.startswith("> "):
            if in_ul or in_ol:
                close_lists()
            if not in_quote:
                out.append("<blockquote>")
                in_quote = True
            out.append(f"<p>{md_inline(s[2:])}</p>")
        elif re.match(r"^[-*]\s+", s):
            if in_ol or in_quote:
                close_lists()
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            item_text = md_inline(re.sub(r"^[-*]\s+", "", s))
            out.append(f"<li>{item_text}</li>")
        elif re.match(r"^\d+\.\s+", s):
            if in_ul or in_quote:
                close_lists()
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            item_text = md_inline(re.sub(r"^\d+\.\s+", "", s))
            out.append(f"<li>{item_text}</li>")
        else:
            close_lists()
            out.append(f"<p>{md_inline(s)}</p>")

    close_lists()
    if in_code:
        out.append("</code></pre>")
    return "\n".join(out)


def split_sections(text: str) -> tuple[dict[str, str], list[tuple[str, str]]]:
    meta: dict[str, str] = {}
    title = ""
    for line in text.splitlines():
        if line.startswith("# ") and not title:
            title = line[2:].strip()
            continue
        if line.startswith("## "):
            break
        m = re.match(r"^([A-Za-z ]+):\s*(.+)$", line)
        if m:
            meta[m.group(1).strip()] = m.group(2).strip()
    meta["Title"] = title

    sections: list[tuple[str, str]] = []
    parts = re.split(r"(?m)^## (.+)$", text)
    for i in range(1, len(parts), 2):
        sections.append((parts[i].strip(), parts[i + 1].strip()))
    return meta, sections


def copy_box(label: str, raw_text: str, rendered_html: str) -> str:
    return (
        '<div class="prompt-card">'
        f'<div class="prompt-card-header"><span>{html.escape(label)}</span>'
        '<button class="copy-btn" type="button" onclick="copyPrompt(this)">Copy Prompt</button></div>'
        f'<textarea class="raw-prompt" hidden>{html.escape(raw_text)}</textarea>'
        f'<div class="prompt-body">{rendered_html}</div>'
        "</div>"
    )


STYLE_CSS = """
:root {
  --bg: #0b0e14;
  --surface: #131823;
  --surface-2: #1a2130;
  --border: #273145;
  --text: #e6ecf5;
  --muted: #9aa7bd;
  --accent: #6366f1;
  --accent-2: #22d3ee;
  --success: #10b981;
  --radius: 12px;
}
[data-theme="light"] {
  --bg: #f8fafc;
  --surface: #ffffff;
  --surface-2: #f1f5f9;
  --border: #e2e8f0;
  --text: #0f172a;
  --muted: #475569;
  --accent: #4f46e5;
  --accent-2: #0284c7;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.65;
}
a { color: var(--accent-2); text-decoration: none; }
a:hover { text-decoration: underline; }
.topbar {
  position: sticky; top: 0; z-index: 50;
  background: rgba(11, 14, 20, 0.92);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--border);
  padding: 0.85rem 1.5rem;
  display: flex; align-items: center; justify-content: space-between; gap: 1rem;
}
[data-theme="light"] .topbar { background: rgba(248, 250, 252, 0.94); }
.brand { font-weight: 800; font-size: 1.05rem; color: var(--text); letter-spacing: -0.02em; }
.brand span { color: var(--accent-2); }
.nav-actions { display: flex; align-items: center; gap: 0.85rem; }
.theme-btn, .copy-btn, .page-btn {
  background: var(--surface-2); color: var(--text); border: 1px solid var(--border);
  border-radius: 8px; padding: 0.42rem 0.85rem; cursor: pointer; font-size: 0.86rem; font-weight: 600;
}
.theme-btn:hover, .copy-btn:hover, .page-btn:hover:not(:disabled) { border-color: var(--accent-2); }
.page-btn.active { background: var(--accent); color: #fff; border-color: var(--accent); }
.page-btn:disabled { opacity: 0.4; cursor: not-allowed; }
.container { max-width: 1180px; margin: 0 auto; padding: 2rem 1.25rem 4rem; }
.hero {
  background: linear-gradient(135deg, rgba(99,102,241,0.16), rgba(34,211,238,0.1));
  border: 1px solid var(--border); border-radius: 16px; padding: 2rem; margin-bottom: 1.75rem;
}
.hero h1 { margin: 0 0 0.5rem; font-size: 2rem; line-height: 1.2; }
.hero p { margin: 0; color: var(--muted); max-width: 780px; }
.stats-row { display: flex; flex-wrap: wrap; gap: 0.75rem; margin-top: 1.25rem; }
.stat-pill {
  background: var(--surface); border: 1px solid var(--border); border-radius: 999px;
  padding: 0.35rem 0.9rem; font-size: 0.85rem; font-weight: 600;
}
.controls {
  display: grid; grid-template-columns: 2fr 1fr; gap: 0.75rem; margin-bottom: 1.25rem;
}
.controls-single {
  margin-bottom: 1.5rem;
}
@media (max-width: 768px) { .controls { grid-template-columns: 1fr; } }
.controls input, .controls select, .controls-single input {
  background: var(--surface); color: var(--text); border: 1px solid var(--border);
  border-radius: 10px; padding: 0.75rem 1rem; font-size: 0.95rem; width: 100%;
}
.grid {
  display: grid; grid-template-columns: repeat(auto-fill, minmax(310px, 1fr)); gap: 1rem;
}
.ideas-grid {
  display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 1rem;
}
.card {
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 1.25rem; display: flex; flex-direction: column; justify-content: space-between;
  transition: transform 0.15s ease, border-color 0.15s ease;
}
.card:hover { transform: translateY(-2px); border-color: var(--accent); }
.cat-card { cursor: pointer; }
.card-id { font-size: 0.78rem; font-weight: 700; color: var(--accent-2); text-transform: uppercase; letter-spacing: 0.05em; }
.card h3 { margin: 0.35rem 0 0.5rem; font-size: 1.1rem; line-height: 1.35; }
.card h3 a { color: var(--text); }
.card-desc { margin: 0.25rem 0 0.5rem; font-size: 0.88rem; color: var(--muted); }
.card-meta { display: flex; flex-wrap: wrap; gap: 0.4rem; margin-top: 0.85rem; align-items: center; }
.badge {
  background: var(--surface-2); border: 1px solid var(--border); border-radius: 6px;
  padding: 0.18rem 0.55rem; font-size: 0.76rem; color: var(--muted);
}
.badge-accent {
  background: rgba(99,102,241,0.18); border-color: rgba(99,102,241,0.45); color: var(--text); font-weight: 600;
}
.pagination-bar {
  display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;
  gap: 0.75rem; margin: 1.25rem 0; padding: 0.85rem 1rem;
  background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
}
.pagination-info { font-size: 0.88rem; color: var(--muted); font-weight: 600; }
.pagination-btns { display: flex; flex-wrap: wrap; gap: 0.4rem; align-items: center; }
.article-wrap { max-width: 920px; margin: 0 auto; }
.breadcrumb { font-size: 0.88rem; color: var(--muted); margin-bottom: 1rem; }
.article-header {
  background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
  padding: 1.75rem; margin-bottom: 1.25rem;
}
.article-header h1 { margin: 0.35rem 0 0.75rem; font-size: 1.8rem; line-height: 1.25; }
.section-nav {
  position: sticky; top: 58px; z-index: 40;
  display: flex; flex-wrap: wrap; gap: 0.5rem;
  background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
  padding: 0.65rem 0.85rem; margin-bottom: 1.25rem;
}
.sec-tab {
  background: var(--surface-2); color: var(--muted); border: 1px solid var(--border);
  border-radius: 8px; padding: 0.42rem 0.85rem; cursor: pointer; font-weight: 600; font-size: 0.85rem;
}
.sec-tab:hover { border-color: var(--accent-2); color: var(--text); }
.sec-tab.active { background: var(--accent); color: #fff; border-color: var(--accent); }
.section-block {
  background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
  padding: 1.5rem; margin-bottom: 1.25rem;
}
.section-block h2 { margin-top: 0; font-size: 1.3rem; border-bottom: 1px solid var(--border); padding-bottom: 0.5rem; }
.prompt-card {
  background: var(--surface-2); border: 1px solid var(--border); border-radius: 10px;
  margin: 1rem 0; overflow: hidden;
}
.prompt-card-header {
  display: flex; justify-content: space-between; align-items: center;
  padding: 0.6rem 1rem; border-bottom: 1px solid var(--border);
  font-weight: 700; font-size: 0.9rem; color: var(--accent-2);
}
.prompt-body { padding: 1rem; font-size: 0.94rem; }
.tabs { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 1rem; }
.tab-btn {
  background: var(--surface-2); color: var(--muted); border: 1px solid var(--border);
  border-radius: 8px; padding: 0.45rem 0.9rem; cursor: pointer; font-weight: 600;
}
.tab-btn.active { background: var(--accent); color: #fff; border-color: var(--accent); }
.tab-panel { display: none; }
.tab-panel.active { display: block; }
code {
  background: var(--surface-2); border: 1px solid var(--border); border-radius: 5px;
  padding: 0.1rem 0.35rem; font-size: 0.88em;
}
blockquote {
  margin: 0.75rem 0; padding: 0.6rem 1rem; border-left: 3px solid var(--accent-2);
  background: rgba(34,211,238,0.06); border-radius: 0 8px 8px 0;
}
.pager { display: flex; justify-content: space-between; gap: 1rem; margin-top: 2rem; flex-wrap: wrap; }
.pager a {
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  padding: 0.75rem 1.1rem; font-weight: 600;
}
"""

APP_JS = """
function toggleTheme() {
  const cur = document.documentElement.getAttribute("data-theme") || "dark";
  const next = cur === "dark" ? "light" : "dark";
  document.documentElement.setAttribute("data-theme", next);
  localStorage.setItem("aifm-theme", next);
}
(function() {
  const saved = localStorage.getItem("aifm-theme");
  if (saved) document.documentElement.setAttribute("data-theme", saved);
})();

function copyPrompt(btn) {
  const raw = btn.closest(".prompt-card").querySelector(".raw-prompt").value;
  navigator.clipboard.writeText(raw).then(() => {
    const old = btn.textContent;
    btn.textContent = "Copied!";
    setTimeout(() => { btn.textContent = old; }, 1600);
  });
}

function switchTab(group, idx, btn) {
  const wrap = btn.closest(".tab-group");
  wrap.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
  wrap.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
  btn.classList.add("active");
  wrap.querySelector(`.tab-panel[data-tab="${idx}"]`).classList.add("active");
}

function filterCategories() {
  const q = (document.getElementById("catSearchInput")?.value || "").toLowerCase().trim();
  const cards = document.querySelectorAll(".cat-card");
  let shown = 0;
  cards.forEach(c => {
    const ok = !q || (c.dataset.search || "").includes(q);
    c.style.display = ok ? "flex" : "none";
    if (ok) shown++;
  });
  const cnt = document.getElementById("catVisibleCount");
  if (cnt) cnt.textContent = shown;
}

function filterIdeaSections(group, btn) {
  document.querySelectorAll(".sec-tab").forEach(b => b.classList.remove("active"));
  if (btn) btn.classList.add("active");
  const blocks = document.querySelectorAll(".idea-section");
  blocks.forEach(b => {
    b.style.display = (group === "all" || b.dataset.secGroup === group) ? "block" : "none";
  });
}

const IDEAS_PER_PAGE = 10;
let currentPage = 1;

function getFilteredIdeas() {
  const q = (document.getElementById("ideaSearchInput")?.value || "").toLowerCase().trim();
  const diff = document.getElementById("ideaDiffSelect")?.value || "";
  const allCards = Array.from(document.querySelectorAll(".idea-card"));
  return allCards.filter(c => {
    const textOk = !q || (c.dataset.search || "").includes(q);
    const diffOk = !diff || (c.dataset.diff || "") === diff;
    return textOk && diffOk;
  });
}

function renderPaginationControls(containerId, totalItems, totalPages) {
  const container = document.getElementById(containerId);
  if (!container) return;
  if (totalItems === 0) {
    container.innerHTML = '<div class="pagination-info">No matching ideas found.</div>';
    return;
  }
  const start = (currentPage - 1) * IDEAS_PER_PAGE + 1;
  const end = Math.min(currentPage * IDEAS_PER_PAGE, totalItems);
  let btns = `<button class="page-btn" type="button" onclick="goToPage(${currentPage - 1})" ${currentPage <= 1 ? "disabled" : ""}>&larr; Prev</button>`;
  for (let p = 1; p <= totalPages; p++) {
    const active = p === currentPage ? " active" : "";
    btns += `<button class="page-btn${active}" type="button" onclick="goToPage(${p})">${p}</button>`;
  }
  btns += `<button class="page-btn" type="button" onclick="goToPage(${currentPage + 1})" ${currentPage >= totalPages ? "disabled" : ""}>Next &rarr;</button>`;
  container.innerHTML =
    `<div class="pagination-info">Showing ${start}&ndash;${end} of ${totalItems} ideas (Page ${currentPage} of ${totalPages})</div>` +
    `<div class="pagination-btns">${btns}</div>`;
}

function applyCategoryPagination(resetPage) {
  const allCards = Array.from(document.querySelectorAll(".idea-card"));
  if (!allCards.length) return;
  if (resetPage) currentPage = 1;

  const filtered = getFilteredIdeas();
  const totalPages = Math.max(1, Math.ceil(filtered.length / IDEAS_PER_PAGE));
  if (currentPage > totalPages) currentPage = totalPages;
  if (currentPage < 1) currentPage = 1;

  const startIdx = (currentPage - 1) * IDEAS_PER_PAGE;
  const endIdx = startIdx + IDEAS_PER_PAGE;
  const visibleSet = new Set(filtered.slice(startIdx, endIdx));

  allCards.forEach(c => {
    c.style.display = visibleSet.has(c) ? "flex" : "none";
  });

  renderPaginationControls("paginationTop", filtered.length, totalPages);
  renderPaginationControls("paginationBottom", filtered.length, totalPages);

  const url = new URL(window.location.href);
  url.searchParams.set("page", String(currentPage));
  window.history.replaceState({}, "", url.toString());
}

function goToPage(page) {
  currentPage = page;
  applyCategoryPagination(false);
  window.scrollTo({ top: 0, behavior: "smooth" });
}

document.addEventListener("DOMContentLoaded", () => {
  if (document.querySelector(".idea-card")) {
    const params = new URLSearchParams(window.location.search);
    const p = parseInt(params.get("page") || "1", 10);
    if (!isNaN(p) && p >= 1) currentPage = p;
    applyCategoryPagination(false);
  }
});
"""


def page_shell(title: str, body_html: str, root_rel: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)} | AIFM Video Library</title>
  <link rel="stylesheet" href="{root_rel}assets/style.css" />
</head>
<body>
  <header class="topbar">
    <a class="brand" href="{root_rel}index.html">AIFM <span>Video Library</span></a>
    <nav class="nav-actions">
      <a href="{root_rel}index.html">All Categories</a>
      <button class="theme-btn" type="button" onclick="toggleTheme()">Theme</button>
    </nav>
  </header>
  <main class="container">
    {body_html}
  </main>
  <script src="{root_rel}assets/app.js"></script>
</body>
</html>
"""


def classify_section_group(heading: str) -> str:
    h = heading.lower()
    if "character" in h:
        return "character"
    if "location" in h:
        return "location"
    if "scene" in h:
        return "scenes"
    if h in (
        "how to generate",
        "prompt engineering breakdown",
        "common mistakes",
        "improvement tips",
        "research references",
        "quality status",
        "recommended settings",
    ):
        return "guide"
    return "overview"


def render_concept_page(
    concept: dict,
    prev_c: dict | None,
    next_c: dict | None,
    cat_map: dict[str, dict],
) -> str:
    md_path = ROOT / concept["path"]
    idea_dir = md_path.parent
    raw = md_path.read_text(encoding="utf-8")
    meta, sections = split_sections(raw)

    cat_slug = concept["category_slug"]
    cat_name = cat_map.get(cat_slug, {}).get("name", concept.get("category_name", cat_slug))

    char_files = sorted((idea_dir / "prompts" / "character-sheets").glob("*.md"))
    loc_files = sorted((idea_dir / "prompts" / "location").glob("*.md"))
    scene_files = sorted((idea_dir / "prompts" / "scenes").glob("*.md"))

    model_tabs: dict[str, str] = {}
    body_blocks: list[str] = []

    for heading, content in sections:
        if heading in ("Main Production Prompt", "Happy Wan Prompt", "Seedance Prompt", "Kling Prompt"):
            model_tabs[heading] = content
            continue
        if heading == "Prompt Files Directory":
            continue

        sec_group = classify_section_group(heading)
        body_blocks.append(
            f'<section class="section-block idea-section" data-sec-group="{sec_group}">'
            f'<h2>{html.escape(heading)}</h2>'
            + md_to_html(content)
            + "</section>"
        )

        if heading == "Production Assets Summary":
            if char_files:
                cards = [
                    copy_box(
                        f.stem.replace("-", " ").title(),
                        f.read_text(encoding="utf-8"),
                        md_to_html(f.read_text(encoding="utf-8")),
                    )
                    for f in char_files
                ]
                body_blocks.append(
                    f'<section class="section-block idea-section" data-sec-group="character">'
                    f'<h2>Character Sheet</h2>{"".join(cards)}</section>'
                )
            if loc_files:
                cards = [
                    copy_box(
                        f.stem.replace("-", " ").title(),
                        f.read_text(encoding="utf-8"),
                        md_to_html(f.read_text(encoding="utf-8")),
                    )
                    for f in loc_files
                ]
                body_blocks.append(
                    f'<section class="section-block idea-section" data-sec-group="location">'
                    f'<h2>Location Sheet</h2>{"".join(cards)}</section>'
                )

        if heading == "Scene Breakdown" and scene_files:
            cards = [
                copy_box(
                    f.stem.replace("-", " ").title(),
                    f.read_text(encoding="utf-8"),
                    md_to_html(f.read_text(encoding="utf-8")),
                )
                for f in scene_files
            ]
            body_blocks.append(
                f'<section class="section-block idea-section" data-sec-group="scenes">'
                f'<h2>Scenes (Production Prompts)</h2>{"".join(cards)}</section>'
            )

    if model_tabs:
        tab_btns = []
        tab_panels = []
        order = ["Main Production Prompt", "Happy Wan Prompt", "Seedance Prompt", "Kling Prompt"]
        idx = 0
        for name in order:
            if name in model_tabs:
                active = " active" if idx == 0 else ""
                short = name.replace(" Prompt", "")
                tab_btns.append(
                    f'<button class="tab-btn{active}" type="button" onclick="switchTab(this, {idx}, this)">{html.escape(short)}</button>'
                )
                tab_panels.append(
                    f'<div class="tab-panel{active}" data-tab="{idx}">'
                    + copy_box(name, model_tabs[name], md_to_html(model_tabs[name]))
                    + "</div>"
                )
                idx += 1
        body_blocks.append(
            '<section class="section-block idea-section tab-group" data-sec-group="scenes">'
            '<h2>Video Prompts</h2>'
            f'<div class="tabs">{"".join(tab_btns)}</div>'
            + "".join(tab_panels)
            + "</section>"
        )

    badges = [
        meta.get("Duration", concept.get("duration", "")),
        meta.get("Difficulty", concept.get("difficulty", "")),
        meta.get("Format", ""),
        meta.get("Recommended Platform", ""),
    ]
    badge_html = "".join(f'<span class="badge">{html.escape(b)}</span>' for b in badges if b)

    section_nav = """
    <div class="section-nav">
      <button class="sec-tab active" type="button" onclick="filterIdeaSections('all', this)">All Sections</button>
      <button class="sec-tab" type="button" onclick="filterIdeaSections('overview', this)">Overview</button>
      <button class="sec-tab" type="button" onclick="filterIdeaSections('character', this)">Character</button>
      <button class="sec-tab" type="button" onclick="filterIdeaSections('location', this)">Location</button>
      <button class="sec-tab" type="button" onclick="filterIdeaSections('scenes', this)">Scenes</button>
      <button class="sec-tab" type="button" onclick="filterIdeaSections('guide', this)">Guide &amp; Tips</button>
    </div>
    """

    pager_left = (
        f'<a href="{html.escape(prev_c["id"])}.html">&larr; {html.escape(prev_c["id"])}: {html.escape(prev_c["title"])}</a>'
        if prev_c
        else "<span></span>"
    )
    pager_right = (
        f'<a href="{html.escape(next_c["id"])}.html">{html.escape(next_c["id"])}: {html.escape(next_c["title"])} &rarr;</a>'
        if next_c
        else "<span></span>"
    )

    article = f"""
    <article class="article-wrap">
      <div class="breadcrumb">
        <a href="../index.html">All Categories</a> /
        <a href="../categories/{html.escape(cat_slug)}.html">{html.escape(cat_name)}</a> /
        <span>{html.escape(concept["id"])}</span>
      </div>
      <div class="article-header">
        <div class="card-id">{html.escape(concept["id"])} &bull; {html.escape(cat_name)}</div>
        <h1>{html.escape(concept["title"])}</h1>
        <div class="card-meta">{badge_html}</div>
      </div>
      {section_nav}
      {"".join(body_blocks)}
      <div class="pager">{pager_left}{pager_right}</div>
    </article>
    """
    return page_shell(f'{concept["id"]}: {concept["title"]}', article, "../")


def main() -> int:
    cats = json.loads((ROOT / "data" / "categories.json").read_text(encoding="utf-8"))["categories"]
    cat_map = {c["slug"]: c for c in cats}
    concepts = json.loads((ROOT / "data" / "library-index.json").read_text(encoding="utf-8"))["concepts"]

    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    (OUT / "concepts").mkdir(parents=True, exist_ok=True)
    (OUT / "categories").mkdir(parents=True, exist_ok=True)

    (OUT / "assets" / "style.css").write_text(STYLE_CSS.strip(), encoding="utf-8")
    (OUT / "assets" / "app.js").write_text(APP_JS.strip(), encoding="utf-8")

    # Build individual concept pages
    for i, c in enumerate(concepts):
        prev_c = concepts[i - 1] if i > 0 else None
        next_c = concepts[i + 1] if i + 1 < len(concepts) else None
        html_str = render_concept_page(c, prev_c, next_c, cat_map)
        (OUT / "concepts" / f"{c['id']}.html").write_text(html_str, encoding="utf-8")

    # Group concepts by category
    by_cat: dict[str, list[dict]] = {c["slug"]: [] for c in cats}
    for c in concepts:
        by_cat.setdefault(c["category_slug"], []).append(c)

    # Build paginated category pages (10 ideas per page)
    for cat in cats:
        slug = cat["slug"]
        items = by_cat.get(slug, [])
        cards = []
        for idx_in_cat, c in enumerate(items, start=1):
            search_blob = f"{c['id']} {c['title']} {c.get('difficulty', '')} {c.get('duration', '')}".lower()
            cards.append(
                f'<article class="card idea-card" data-search="{html.escape(search_blob)}" '
                f'data-diff="{html.escape(c.get("difficulty", ""))}">'
                f'<div><div class="card-id">#{idx_in_cat:02d} &bull; {html.escape(c["id"])}</div>'
                f'<h3><a href="../concepts/{html.escape(c["id"])}.html">{html.escape(c["title"])}</a></h3></div>'
                f'<div class="card-meta">'
                f'<span class="badge">{html.escape(c.get("duration", ""))}</span>'
                f'<span class="badge">{html.escape(c.get("difficulty", ""))}</span>'
                f'<span class="badge badge-accent">Character &bull; Location &bull; Scenes</span>'
                f"</div></article>"
            )

        cat_desc = cat.get("description", "")
        cat_body = f"""
        <div class="breadcrumb"><a href="../index.html">All Categories</a> / {html.escape(cat["name"])}</div>
        <div class="hero">
          <h1>{html.escape(cat["id"])}. {html.escape(cat["name"])}</h1>
          <p>{html.escape(cat_desc)} ({len(items)} concepts &mdash; 10 ideas per page. Click any idea to view Character Sheet, Location Sheet, and Scene-by-Scene prompts.)</p>
        </div>
        <section class="controls">
          <input id="ideaSearchInput" type="search" placeholder="Search ideas in {html.escape(cat['name'])}..." oninput="applyCategoryPagination(true)" />
          <select id="ideaDiffSelect" onchange="applyCategoryPagination(true)">
            <option value="">All Difficulties</option>
            <option value="Beginner">Beginner</option>
            <option value="Intermediate">Intermediate</option>
            <option value="Advanced">Advanced</option>
          </select>
        </section>
        <div id="paginationTop" class="pagination-bar"></div>
        <section class="ideas-grid">
          {"".join(cards) if cards else "<p>No concepts published in this category yet.</p>"}
        </section>
        <div id="paginationBottom" class="pagination-bar"></div>
        """
        (OUT / "categories" / f"{slug}.html").write_text(
            page_shell(cat["name"], cat_body, "../"), encoding="utf-8"
        )

    # Build starting homepage (index.html) showing all 50 categories
    cat_cards = []
    for cat in cats:
        slug = cat["slug"]
        items = by_cat.get(slug, [])
        cat_id = cat["id"]
        code = cat.get("code", "")
        desc = cat.get("description", f"Explore {len(items)} ideas divided into Character, Location, and Scene prompts.")
        search_blob = f"{cat_id} {code} {cat['name']} {desc} {slug}".lower()
        cat_cards.append(
            f'<article class="card cat-card" data-search="{html.escape(search_blob)}" '
            f'onclick="window.location.href=\'categories/{html.escape(slug)}.html\'">'
            f'<div><div class="card-id">Category {html.escape(cat_id)} &bull; {html.escape(code)}</div>'
            f'<h3><a href="categories/{html.escape(slug)}.html">{html.escape(cat["name"])}</a></h3>'
            f'<p class="card-desc">{html.escape(desc)}</p></div>'
            f'<div class="card-meta">'
            f'<span class="badge badge-accent">{len(items)} Ideas</span>'
            f'<span class="badge">10 per page</span>'
            f"</div></article>"
        )

    index_body = f"""
    <section class="hero">
      <h1>AIFM &ndash; Ultimate AI Video Library</h1>
      <p>Choose a category below to browse <strong>{len(concepts):,} original AI video concepts</strong>. Every category is paginated at 10 ideas per page, and every idea is organized into Character, Location, Scene prompts, and production guides.</p>
      <div class="stats-row">
        <span class="stat-pill"><span id="catVisibleCount">{len(cats)}</span> / {len(cats)} Categories</span>
        <span class="stat-pill">{len(concepts):,} Total Ideas</span>
        <span class="stat-pill">10 Ideas per Page</span>
        <span class="stat-pill">Character + Location + Scenes</span>
      </div>
    </section>
    <section class="controls-single">
      <input id="catSearchInput" type="search" placeholder="Search all 50 categories by name or code (e.g. Product, Fashion, Podcast, Travel)..." oninput="filterCategories()" />
    </section>
    <section class="grid">
      {"".join(cat_cards)}
    </section>
    """
    (OUT / "index.html").write_text(page_shell("Home", index_body, "./"), encoding="utf-8")
    print(f"Built static GitHub Pages blog in _site/ ({len(concepts)} concept pages, {len(cats)} category pages).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
