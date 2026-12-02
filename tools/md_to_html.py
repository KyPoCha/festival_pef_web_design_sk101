#!/usr/bin/env python3
"""Převede report v Markdownu (např. review.md) na HTML pro tisk do PDF (jen standardní knihovna).

Podporuje: nadpisy, odstavce, tabulky, odrážky (i vnořené), obrázky, tučné písmo, kód, odkazy.
Pro tisk: každá hlavní kapitola (##) kromě první začíná na nové stránce a blok ### (např. jeden
nález) se nerozdělí mezi dvě stránky.

Použití:  python3 tools/md_to_html.py review.md /tmp/review.html "Název dokumentu"
          node tools/print_pdf.js /tmp/review.html review.pdf "Text v zápatí"
"""
import html
import os
import re
import sys

src, out, title = sys.argv[1], sys.argv[2], sys.argv[3]
BASE = os.path.dirname(os.path.abspath(src))
lines = open(src, encoding="utf-8").read().splitlines()


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"(https?://[^\s<)]+)", r'<a href="\1">\1</a>', t)
    return t


body, i, h2_count = [], 0, 0
while i < len(lines):
    ln = lines[i]
    if not ln.strip():
        i += 1
        continue
    m = re.match(r"^(#{1,4}) (.*)", ln)
    if m:
        n = len(m.group(1))
        cls = ""
        if n == 2:
            cls = ' class="newpage"' if h2_count else ""
            h2_count += 1
        body.append(f"<h{n}{cls}>{inline(m.group(2))}</h{n}>")
        i += 1
        continue
    if re.fullmatch(r"(\s*!\[[^\]]*\]\([^)]+\)\s*)+", ln):
        figs = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", ln)
        body.append('<div class="figs">' + "".join(
            f'<figure><img src="file://{os.path.join(BASE, path)}" alt="{html.escape(alt)}"><figcaption>{html.escape(alt)}</figcaption></figure>'
            for alt, path in figs) + "</div>")
        i += 1
        continue
    if ln.strip() == "---":
        body.append("<hr>")
        i += 1
        continue
    if ln.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
            i += 1
        head, rest = rows[0], rows[2:]
        cls = ' class="meta"' if all(not h for h in head) else ""
        t = [f"<table{cls}>"]
        if not cls:
            t.append("<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>")
        t.append("<tbody>" + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rest) + "</tbody></table>")
        body.append("".join(t))
        continue
    if re.match(r"^(- |\d+\. )", ln):
        ordered = bool(re.match(r"^\d+\. ", ln))
        items = []
        while i < len(lines) and re.match(r"^\s*(- |\d+\. )", lines[i]):
            items.append((lines[i].startswith("  "), re.sub(r"^\s*(- |\d+\. )", "", lines[i])))
            i += 1
        tag = "ol" if ordered else "ul"
        body.append(f"<{tag}>" + "".join(f'<li{" class=nested" if nested else ""}>{inline(x)}</li>' for nested, x in items) + f"</{tag}>")
        continue
    para = []
    while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||- |\d+\. |---|!\[)", lines[i]):
        para.append(lines[i])
        i += 1
    if para:
        body.append(f"<p>{inline(' '.join(para))}</p>")
    else:
        i += 1

# Blok ### s obsahem až po další nadpis zůstane pohromadě na jedné stránce
grouped, block = [], None
for part in body:
    if part.startswith("<h3"):
        if block:
            grouped.append('<section class="block">' + "".join(block) + "</section>")
        block = [part]
    elif part.startswith(("<h1", "<h2")):
        if block:
            grouped.append('<section class="block">' + "".join(block) + "</section>")
            block = None
        grouped.append(part)
    elif block is not None:
        block.append(part)
    else:
        grouped.append(part)
if block:
    grouped.append('<section class="block">' + "".join(block) + "</section>")

css = """
@page { size: A4; margin: 16mm 14mm 18mm; }
:root { --ink: #1b1f2a; --muted: #5b6375; --line: #d9dde6; --accent: #0f7b5f; --soft: #f3f6f8; }
body { font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; color: var(--ink); font-size: 9.6pt; line-height: 1.45; margin: 0; }
h1 { font-size: 19pt; line-height: 1.2; margin: 0 0 10pt; color: #0b1220; border-bottom: 3px solid var(--accent); padding-bottom: 6pt; }
h2 { font-size: 13pt; margin: 16pt 0 6pt; color: #0b1220; break-after: avoid; }
h2.newpage { break-before: page; margin-top: 0; }
h3 { font-size: 11pt; margin: 12pt 0 5pt; color: var(--accent); break-after: avoid; }
p { margin: 0 0 6pt; }
ul, ol { margin: 0 0 7pt; padding-left: 16pt; }
li { margin: 0 0 2.5pt; }
li.nested { margin-left: 14pt; list-style: circle; }
hr { display: none; }
section.block { break-inside: avoid; }
table { width: 100%; border-collapse: collapse; margin: 4pt 0 9pt; font-size: 8.6pt; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { background: var(--soft); text-align: left; font-weight: 650; border-bottom: 1.5px solid #b9c0cc; padding: 3pt 5pt; vertical-align: bottom; }
td { border-bottom: 1px solid var(--line); padding: 2.6pt 5pt; vertical-align: top; }
table.meta td { border: 0; padding: 1.5pt 8pt 1.5pt 0; font-size: 9.4pt; }
table.meta td:first-child { white-space: nowrap; color: var(--muted); }
code { font-family: "SF Mono", Menlo, Consolas, monospace; font-size: 8.4pt; background: var(--soft); padding: 0 2pt; border-radius: 2pt; }
a { color: #0b5ea8; text-decoration: none; word-break: break-all; }
strong { font-weight: 650; }
.figs { display: flex; gap: 10pt; margin: 4pt 0 10pt; break-inside: avoid; break-before: avoid; flex-wrap: wrap; }
.figs figure { margin: 0; width: 36mm; }
.figs img { width: 100%; border: 1px solid var(--line); border-radius: 3pt; display: block; }
.figs figcaption { font-size: 7.6pt; color: var(--muted); margin-top: 2pt; }
"""
doc = (f'<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
       f"<style>{css}</style></head><body>{''.join(grouped)}</body></html>")
open(out, "w", encoding="utf-8").write(doc)
print("HTML:", out)
