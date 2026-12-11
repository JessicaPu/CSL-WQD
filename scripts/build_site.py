import html
import re
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "https://github.com/JessicaPu/CSL-WQD"
RAW = "https://raw.githubusercontent.com/JessicaPu/CSL-WQD/main/"
TICK = chr(96)
PAGES = {
    "README.md": ("index.html", "Overview"),
    "docs/CATALOG_eng.md": ("catalog.html", "Data catalog"),
    "docs/DATA_DICTIONARY_eng.md": ("data-dictionary.html", "Data dictionary"),
}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def resolve_link(target, source):
    if urlparse(target).scheme or target.startswith("#"):
        return target
    resolved = (ROOT / source).parent.joinpath(target).resolve()
    relative = resolved.relative_to(ROOT).as_posix()
    aliases = {"docs/CATALOG.md": "docs/CATALOG_eng.md", "docs/DATA_DICTIONARY.md": "docs/DATA_DICTIONARY_eng.md"}
    relative = aliases.get(relative, relative)
    if relative in PAGES:
        return PAGES[relative][0]
    if relative.startswith("data/"):
        return RAW + relative
    return REPOSITORY + "/blob/main/" + relative


def inline(text, source):
    pattern = rf"({TICK}[^{TICK}]+{TICK}|\[[^\]]+\]\([^)]+\)|\*\*[^*]+\*\*)"
    parts = []
    for token in re.split(pattern, text):
        if token.startswith(TICK) and token.endswith(TICK):
            parts.append("<code>" + html.escape(token[1:-1]) + "</code>")
        elif token.startswith("**") and token.endswith("**"):
            parts.append("<strong>" + html.escape(token[2:-2]) + "</strong>")
        elif re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", token):
            label, target = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", token).groups()
            parts.append('<a href="' + html.escape(resolve_link(target, source), quote=True) + '">' + html.escape(label) + "</a>")
        else:
            parts.append(html.escape(token))
    return "".join(parts)


def render_markdown(markdown, source):
    lines = markdown.splitlines()
    rendered = []
    headings = []
    position = 0
    while position < len(lines):
        line = lines[position].strip()
        if not line:
            position += 1
            continue
        if line.startswith(TICK * 3):
            language = line[3:].strip() or "text"
            code_lines = []
            position += 1
            while position < len(lines) and not lines[position].startswith(TICK * 3):
                code_lines.append(lines[position])
                position += 1
            code = html.escape("\n".join(code_lines))
            rendered.append(f'<div class="code-block"><div class="code-toolbar"><span>{html.escape(language)}</span><button type="button" class="copy-code">Copy code</button></div><pre><code>{code}</code></pre></div>')
            position += 1
            continue
        heading = re.match(r"^(#{1,3}) (.+)$", line)
        if heading:
            level = len(heading[1])
            title = heading[2]
            anchor = slug(title)
            if level > 1:
                headings.append((title, anchor, level))
                rendered.append(f'<h{level} id="{anchor}">{inline(title, source)}</h{level}>')
            position += 1
            continue
        if line.startswith("|") and position + 1 < len(lines) and re.match(r"^\|\s*:?-", lines[position + 1]):
            rows = []
            while position < len(lines) and lines[position].strip().startswith("|"):
                rows.append([cell.strip() for cell in lines[position].strip().strip("|").split("|")])
                position += 1
            header = "".join('<th scope="col">' + inline(cell, source) + "</th>" for cell in rows[0])
            body = "".join("<tr>" + "".join("<td>" + inline(cell, source) + "</td>" for cell in row) + "</tr>" for row in rows[2:])
            rendered.append('<div class="table-scroll" tabindex="0" role="region" aria-label="Scrollable data table"><table><thead><tr>' + header + "</tr></thead><tbody>" + body + "</tbody></table></div>")
            continue
        if line.startswith("- "):
            items = []
            while position < len(lines) and lines[position].strip().startswith("- "):
                items.append("<li>" + inline(lines[position].strip()[2:], source) + "</li>")
                position += 1
            rendered.append("<ul>" + "".join(items) + "</ul>")
            continue
        paragraph = [line]
        position += 1
        while position < len(lines) and lines[position].strip() and not lines[position].startswith(("#", TICK * 3, "|", "- ")):
            paragraph.append(lines[position].strip())
            position += 1
        rendered.append("<p>" + inline(" ".join(paragraph), source) + "</p>")
    return "\n".join(rendered), headings


def hero():
    return """
    <section class="hero" aria-labelledby="hero-title">
      <div class="hero-copy">
        <div class="eyebrow"><span class="live-dot"></span> COLLABORATIVE SENSING LABORATORY</div>
        <h1 id="hero-title">CSL WQD<br><span>Water Quality<br>Dataset</span></h1>
        <p>A multilake multimodal dataset pairing water quality observations with remote sensing, meteorology, land cover, and nighttime lights across the North American Great Lakes.</p>
        <div class="hero-actions"><a class="button primary" href="#data-coverage">Explore the data <span aria-hidden="true">↗</span></a><a class="text-link" href="https://github.com/JessicaPu/CSL-WQD/archive/refs/heads/main.zip">Download dataset <span aria-hidden="true">↓</span></a></div>
        <div class="hero-footnote">HDF5 FORMAT <span>·</span> 2016–2024 <span>·</span> 6 WATER QUALITY PARAMETERS</div>
      </div>
      <div class="lake-panel">
        <div class="panel-label"><span>THE GREAT LAKES / NORTH AMERICA</span><span class="panel-cross" aria-hidden="true">+</span></div>
        <div class="lake-row"><span class="lake-number">01</span><div><h2>Lake Erie</h2><p>2017–2024 · 6 parameter files</p></div><div class="lake-count"><strong>818</strong><span>parameter samples</span></div></div>
        <div class="lake-row"><span class="lake-number">02</span><div><h2>Lake Ontario</h2><p>2016–2023 · 6 parameter files</p></div><div class="lake-count"><strong>740</strong><span>parameter samples</span></div></div>
        <div class="lake-row"><span class="lake-number">03</span><div><h2>Lake Superior</h2><p>2016–2024 · 6 parameter files</p></div><div class="lake-count"><strong>652</strong><span>parameter samples</span></div></div>
        <div class="panel-bottom"><span class="modality">OBSERVATION</span><span aria-hidden="true">+</span><span class="modality">IMAGE</span><span aria-hidden="true">+</span><span class="modality">CONTEXT</span></div>
      </div>
    </section>
    <section class="metrics" aria-label="Dataset at a glance">
      <div><strong>2,210</strong><span>Parameter samples</span></div><div><strong>18</strong><span>HDF5 files</span></div><div><strong>8</strong><span>Spectral bands</span></div><div><strong>11 × 11</strong><span>Image patch size</span></div>
    </section>"""


def build_page(source, filename, title):
    markdown = (ROOT / source).read_text(encoding="utf-8")
    content, headings = render_markdown(markdown, source)
    is_home = filename == "index.html"
    navigation = "".join(f'<a href="#{anchor}">{html.escape(label)}</a>' for label, anchor, level in headings)
    resource_links = "".join(f'<a href="{target}">{html.escape(label)} <span aria-hidden="true">↗</span></a>' for target, label in PAGES.values())
    summary = "Browse all 18 parameter files and download the data for each lake." if filename == "catalog.html" else "Field definitions, array shapes, encoding, and feature availability."
    introduction = hero() if is_home else f'<section class="document-hero"><div class="eyebrow">CSL WQD / DOCUMENTATION</div><h1>{html.escape(title)}</h1><p>{summary}</p><a class="text-link" href="index.html">← Back to overview</a></section>'
    document_title = "Dataset documentation" if is_home else title
    menu = "".join(f'<a href="{target}"' + (' aria-current="page"' if target == filename else "") + f'>{label}</a>' for target, label in PAGES.values())
    page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="CSL WQD: the Collaborative Sensing Laboratory water quality dataset for Lakes Erie, Ontario, and Superior. 2,210 parameter samples, 18 HDF5 files, 2016–2024.">
  <meta name="theme-color" content="#0b5554">
  <title>CSL WQD — {html.escape(title)}</title>
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="assets/style.css">
  <script src="assets/site.js" defer></script>
</head>
<body>
  <a class="skip-link" href="#documentation">Skip to documentation</a>
  <header class="site-header"><a class="brand" href="index.html"><img src="assets/favicon.svg" width="34" height="34" alt=""><span>CSL WQD<span class="brand-tag">DATASET</span></span></a><nav aria-label="Main navigation">{menu}<a class="github-link" href="{REPOSITORY}">GitHub <span aria-hidden="true">↗</span></a></nav></header>
  <main class="page-shell">
    {introduction}
    <div class="documentation-layout" id="documentation">
      <aside class="sidebar"><div class="sidebar-sticky"><div class="eyebrow">ON THIS PAGE</div><nav aria-label="On this page"><a href="#document-start">{html.escape(document_title)}</a>{navigation}</nav><div class="sidebar-resources"><div class="eyebrow">RESOURCES</div>{resource_links}<a href="{REPOSITORY}/blob/main/README_zh.md">中文说明 <span aria-hidden="true">↗</span></a><a href="{REPOSITORY}/archive/refs/heads/main.zip">Download all files <span aria-hidden="true">↓</span></a></div></div></aside>
      <article class="prose"><div class="document-kicker">CSL WQD / {html.escape(title.upper())}</div><h2 class="document-title" id="document-start">{html.escape(document_title)}</h2>{content}</article>
    </div>
  </main>
  <footer class="site-footer"><a class="brand" href="index.html">CSL WQD</a><span>Collaborative Sensing Laboratory</span><a href="{REPOSITORY}/blob/main/{source}">Read the source Markdown <span aria-hidden="true">↗</span></a></footer>
</body>
</html>
"""
    (ROOT / "docs" / filename).write_text(page, encoding="utf-8")
    print(f"Built docs/{filename}")


if __name__ == "__main__":
    for source_path, (output_name, page_title) in PAGES.items():
        build_page(source_path, output_name, page_title)
