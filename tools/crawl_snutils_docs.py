#!/usr/bin/env python3
"""Crawl https://snutils.com/docs (server-rendered Next.js + Markdoc) into Markdown + JSON.

Stdlib only. Discovers pages from the sitemap, extracts the #docs-markdoc-root
content, converts it to Markdown, and writes under OUT (env SNUTILS_DOCS_OUT,
default /home/ron/snutils-docs):
  OUT/pages/<section>/<slug>.md   one file per docs page (YAML front matter)
  OUT/pages/index.md              /docs landing page, generated from the manifest
  OUT/manifest.json               index of every page
  OUT/snutils-docs-all.md         single concatenated file for agent ingestion
  OUT/errors.json                 fetch/extract failures (empty list when clean)

Exit code 1 if any page failed to fetch or extract.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

BASE = "https://snutils.com"
SITEMAP = BASE + "/sitemap.xml"
OUT = os.environ.get("SNUTILS_DOCS_OUT", "/home/ron/snutils-docs")
UA = "Mozilla/5.0 (X11; Linux x86_64) snutils-docs-archiver/1.0"
DELAY = 0.3

VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr", "col", "area", "base", "embed", "param", "track"}
SKIP = {"script", "style", "noscript", "svg", "button", "template", "iframe", "head"}
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
BLOCK_LIKE = {
    "p", "div", "section", "article", "header", "footer", "main", "nav", "ul", "ol", "li",
    "pre", "table", "blockquote", "aside", "hr", "details", "figure", "dl", "dt", "dd",
} | HEADINGS


class Node:
    __slots__ = ("tag", "attrs", "children", "parent", "text")

    def __init__(self, tag, attrs=None, parent=None):
        self.tag = tag
        self.attrs = dict(attrs or [])
        self.children = []
        self.parent = parent
        self.text = None


class TreeBuilder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.stack[-1])
        self.stack[-1].children.append(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(Node(tag, attrs, self.stack[-1]))

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        t = Node("#text")
        t.text = data
        t.parent = self.stack[-1]
        self.stack[-1].children.append(t)


def flatten(n, out):
    for c in n.children:
        if c.tag != "#text":
            out.append(c)
            flatten(c, out)
    return out


def classes(n):
    return n.attrs.get("class", "") or ""


def find_first(n, pred):
    for c in n.children:
        if c.tag == "#text":
            continue
        if pred(c):
            return c
        r = find_first(c, pred)
        if r is not None:
            return r
    return None


def iter_tags(n, tag):
    for c in n.children:
        if c.tag == tag:
            yield c
        if c.tag != "#text":
            yield from iter_tags(c, tag)


def raw_text(n):
    if n.tag == "#text":
        return n.text
    return "".join(raw_text(c) for c in n.children)


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def norm_para(s):
    lines = [re.sub(r"[ \t\r\f\v]+", " ", line).strip() for line in s.split("\n")]
    return "\n".join(lines).strip()


def absurl(h, page_url):
    return urljoin(page_url, h)


def inline_node(c, page_url):
    t = c.tag
    if t == "#text":
        return re.sub(r"\s+", " ", c.text)
    if t in SKIP:
        return ""
    if t == "br":
        return "\n"
    if t == "img":
        src = c.attrs.get("src", "")
        return f"![{c.attrs.get('alt', '')}]({absurl(src, page_url)})" if src else ""
    if t in ("code", "kbd", "samp"):
        s = raw_text(c)
        return f"`{s}`" if s.strip() else ""
    if t == "a":
        s = norm(inline(c, page_url))
        h = c.attrs.get("href", "")
        if not s:
            return ""
        if not h or h.startswith("#"):
            return s
        return f"[{s}]({absurl(h, page_url)})"
    if t in ("strong", "b"):
        s = norm(inline(c, page_url))
        return f"**{s}**" if s else ""
    if t in ("em", "i"):
        s = norm(inline(c, page_url))
        return f"*{s}*" if s else ""
    if t in BLOCK_LIKE:
        return " " + inline(c, page_url) + " "
    return inline(c, page_url)


def inline(n, page_url):
    return "".join(inline_node(c, page_url) for c in n.children)


def blocks_nodes(nodes, page_url):
    out, buf = [], []

    def flush():
        s = norm_para("".join(buf))
        buf.clear()
        if s:
            out.append(s)

    for c in nodes:
        if c.tag in SKIP:
            continue
        if c.tag == "#text" or c.tag not in BLOCK_LIKE:
            buf.append(inline_node(c, page_url))
        else:
            flush()
            out.extend(block_one(c, page_url))
    flush()
    return out


def list_items(c, ordered, depth, page_url):
    lines = []
    i = 0
    pad = "  " * depth
    for li in c.children:
        if li.tag != "li":
            continue
        i += 1
        marker = f"{i}." if ordered else "-"
        others = [ch for ch in li.children if ch.tag not in ("ul", "ol")]
        nested = [ch for ch in li.children if ch.tag in ("ul", "ol")]
        text = "\n\n".join(blocks_nodes(others, page_url)).strip()
        tl = text.split("\n")
        ind = pad + " " * (len(marker) + 1)
        lines.append(pad + marker + (" " + tl[0] if tl and tl[0] else ""))
        for line in tl[1:]:
            lines.append(ind + line if line.strip() else "")
        for sub in nested:
            lines.extend(list_items(sub, sub.tag == "ol", depth + 1, page_url))
    return lines


def table_md(c, page_url):
    rows = []
    for tr in iter_tags(c, "tr"):
        cells = [norm(inline(td, page_url)).replace("|", "\\|")
                 for td in tr.children if td.tag in ("td", "th")]
        if cells:
            rows.append(cells)
    if not rows:
        return []
    w = max(len(r) for r in rows)
    rows = [r + [""] * (w - len(r)) for r in rows]
    lines = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * w]
    lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return ["\n".join(lines)]


def _wrap_li(li):
    holder = Node("ul")
    holder.children = [li]
    return holder


def block_one(c, page_url):
    t = c.tag
    if t in HEADINGS:
        s = norm(inline(c, page_url))
        return [f"{'#' * int(t[1])} {s}"] if s else []
    if t == "p":
        s = norm_para(inline(c, page_url))
        return [s] if s else []
    if t == "pre":
        code = find_first(c, lambda n: n.tag == "code")
        m = re.search(r"language-([\w+-]+)", classes(code) if code else "")
        lang = m.group(1) if m else ""
        text = raw_text(c).strip("\n")
        fence = "```" if "```" not in text else "````"
        return [f"{fence}{lang}\n{text}\n{fence}"]
    if t in ("ul", "ol"):
        return ["\n".join(list_items(c, t == "ol", 0, page_url))]
    if t == "li":
        return ["\n".join(list_items(_wrap_li(c), False, 0, page_url))]
    if t == "table":
        return table_md(c, page_url)
    if t == "hr":
        return ["---"]
    if t in ("aside", "blockquote"):
        m = re.search(r"callout-(\w+)", classes(c))
        kind = m.group(1).capitalize() if m else None
        content = find_first(c, lambda n: "callout-content" in classes(n)) or c
        body = "\n\n".join(blocks_nodes(content.children, page_url))
        if not body.strip():
            return []
        q = "\n".join(("> " + line) if line.strip() else ">" for line in body.split("\n"))
        if kind:
            q = f"> **{kind}**\n>\n" + q
        return [q]
    return blocks_nodes(c.children, page_url)


def extract(html_text, page_url):
    tb = TreeBuilder()
    tb.feed(html_text)
    tb.close()
    root = tb.root
    main = find_first(root, lambda n: n.attrs.get("id") == "docs-markdoc-root")
    if main is None:
        raise RuntimeError("docs-markdoc-root not found")
    flat = flatten(root, [])
    h1_idx = next((i for i, n in enumerate(flat) if n.tag == "h1"), None)
    title, desc = "", ""
    if h1_idx is not None:
        title = norm(inline(flat[h1_idx], page_url))
        # subtitle = first h2 that follows the page h1 (skips sidebar h2s)
        h2 = next((n for n in flat[h1_idx + 1:] if n.tag == "h2"), None)
        desc = norm(inline(h2, page_url)) if h2 else ""
    m = re.search(r"Last updated:\s*(?:<!-- -->)?\s*([A-Za-z]+ \d{1,2}, \d{4})", html_text)
    last_updated = m.group(1) if m else ""
    body = "\n\n".join(blocks_nodes(main.children, page_url))
    return {"title": title, "description": desc, "last_updated": last_updated, "body": body}


def fetch(url, tries=3):
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", errors="replace")
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            last = e
            time.sleep(1 + attempt)
    raise last


def discover_urls():
    xml = fetch(SITEMAP)
    locs = re.findall(r"<loc>([^<]+)</loc>", xml)
    return sorted({u.strip() for u in locs if urlparse(u.strip()).path.startswith("/docs")})


def page_rel(url):
    path = urlparse(url).path.rstrip("/")
    rel = path[len("/docs"):].strip("/")
    return rel or "index"


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def write_index_page(manifest, pages_dir):
    """/docs is streamed client-side (no static content container); build it from the manifest."""
    by_section = {}
    for m in manifest:
        by_section.setdefault(m["section"], []).append(m)
    md = ("---\n"
          "title: \"Documentation\"\n"
          "description: \"Tutorials and guide to get started with the platform\"\n"
          f"source: \"{BASE}/docs\"\n"
          "section: \"root\"\n"
          "last_updated: \"\"\n"
          "generated: true\n"
          "---\n\n"
          "# Documentation\n\n"
          "> Tutorials and guide to get started with the platform\n\n")
    for sec in sorted(by_section):
        md += f"## {sec}\n\n"
        for m in sorted(by_section[sec], key=lambda x: x["file"]):
            md += f"- [{m['title'] or m['url']}]({m['url']})\n"
        md += "\n"
    os.makedirs(pages_dir, exist_ok=True)
    with open(os.path.join(pages_dir, "index.md"), "w", encoding="utf-8") as f:
        f.write(md)
    return {"url": BASE + "/docs", "title": "Documentation",
            "description": "Tutorials and guide to get started with the platform",
            "section": "root", "last_updated": "",
            "file": os.path.join("pages", "index.md"), "chars": len(md)}


def main():
    urls = discover_urls()
    print(f"discovered {len(urls)} docs urls", flush=True)
    pages_dir = os.path.join(OUT, "pages")
    manifest, errors = [], []
    for url in urls:
        if url.rstrip("/") == BASE + "/docs":
            continue  # handled by write_index_page
        rel = page_rel(url)
        section = rel.split("/")[0] if "/" in rel else rel
        fpath = os.path.join(pages_dir, rel + ".md")
        try:
            page = extract(fetch(url), url)
        except Exception as e:
            errors.append({"url": url, "error": repr(e)})
            print(f"ERROR {url}: {e!r}", flush=True)
            time.sleep(DELAY)
            continue
        front = (
            "---\n"
            f"title: {yaml_str(page['title'])}\n"
            f"description: {yaml_str(page['description'])}\n"
            f"source: {yaml_str(url)}\n"
            f"section: {yaml_str(section)}\n"
            f"last_updated: {yaml_str(page['last_updated'])}\n"
            "---\n\n"
        )
        md = front + (f"# {page['title']}\n\n" if page["title"] else "")
        if page["description"]:
            md += f"> {page['description']}\n\n"
        md += page["body"] + "\n"
        os.makedirs(os.path.dirname(fpath), exist_ok=True)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(md)
        manifest.append({
            "url": url,
            "title": page["title"],
            "description": page["description"],
            "section": section,
            "last_updated": page["last_updated"],
            "file": os.path.relpath(fpath, OUT),
            "chars": len(md),
        })
        print(f"ok {rel} ({len(md)} chars)", flush=True)
        time.sleep(DELAY)

    manifest.append(write_index_page(manifest, pages_dir))
    manifest.sort(key=lambda m: m["file"])
    with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump({"source": BASE + "/docs", "page_count": len(manifest),
                   "error_count": len(errors), "pages": manifest}, f, indent=2, ensure_ascii=False)
    with open(os.path.join(OUT, "errors.json"), "w", encoding="utf-8") as f:
        json.dump(errors, f, indent=2, ensure_ascii=False)

    parts = ["# SN Utils Documentation (snutils.com/docs)\n",
             f"Pages: {len(manifest)}. Source index: {BASE}/docs\n", "## Contents\n"]
    for m in manifest:
        parts.append(f"- [{m['title'] or m['url']}]({m['file']}) — {m['section']}")
    parts.append("")
    for m in manifest:
        with open(os.path.join(OUT, m["file"]), encoding="utf-8") as f:
            text = f.read()
        text = re.sub(r"\A---\n.*?\n---\n\n", "", text, count=1, flags=re.S)
        parts.append("\n---\n\n<!-- source: " + m["url"] + " -->\n\n" + text)
    with open(os.path.join(OUT, "snutils-docs-all.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))

    print(f"DONE pages={len(manifest)} errors={len(errors)} out={OUT}", flush=True)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
