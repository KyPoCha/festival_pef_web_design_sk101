#!/usr/bin/env python3
"""Strukturní kontrola HTML všech stránek webu (jen standardní knihovna).

Kontroluje nejčastější chyby, které hlásí validátor W3C: neuzavřené a špatně vnořené značky,
nepovolené potomky seznamů a tabulek, interaktivní prvky uvnitř odkazů a tlačítek, blokové prvky
v odstavci, zdvojené atributy, odkazy na neexistující id, obrázky bez alt a pole formuláře bez popisku.
Nenahrazuje validátor W3C (nekontroluje úplný obsahový model ani hodnoty všech atributů).

Spuštění: python3 tools/check_html.py [složka-webu]
"""
import sys
from html.parser import HTMLParser
from pathlib import Path

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
# značky, jejichž konec smí chybět – pro jednoduchost je vyžadujeme jen u p, li, dt, dd, option, tr, td, th
OPTIONAL_END = {"p", "li", "dt", "dd", "option", "tr", "td", "th", "thead", "tbody", "tfoot"}
BLOCK = {"address", "article", "aside", "blockquote", "details", "div", "dl", "fieldset", "figure", "footer", "form",
         "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "main", "nav", "ol", "p", "pre", "section", "table", "ul"}
INTERACTIVE = {"a", "button", "details", "input", "label", "select", "textarea"}
CHILDREN = {"ul": {"li", "script", "template"}, "ol": {"li", "script", "template"}, "dl": {"dt", "dd", "div", "script", "template"},
            "table": {"caption", "colgroup", "thead", "tbody", "tfoot", "tr", "script", "template"},
            "thead": {"tr"}, "tbody": {"tr"}, "tfoot": {"tr"}, "tr": {"td", "th"}, "select": {"option", "optgroup"}}
LABELABLE = {"input", "select", "textarea"}


class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors, self.ids, self.refs, self.controls, self.label_for = [], [], {}, [], [], set()

    def err(self, msg):
        self.errors.append(f"řádek {self.getpos()[0]}: {msg}")

    def handle_starttag(self, tag, attrs):
        names = [a for a, _ in attrs]
        dup = {a for a in names if names.count(a) > 1}
        if dup:
            self.err(f"<{tag}> má zdvojený atribut {', '.join(sorted(dup))}")
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                self.err(f'id="{a["id"]}" je na stránce dvakrát')
            self.ids[a["id"]] = tag
        for ref in ("aria-labelledby", "aria-describedby", "aria-controls"):
            for i in (a.get(ref) or "").split():
                self.refs.append((self.getpos()[0], ref, i))
        if tag == "label" and a.get("for"):
            self.refs.append((self.getpos()[0], "for", a["for"]))
            self.label_for.add(a["for"])
        if tag == "img" and "alt" not in a:
            self.err("<img> bez atributu alt")
        if tag in LABELABLE and a.get("type") not in ("hidden", "submit", "button", "reset"):
            in_label = any(t == "label" for t, _ in self.stack)
            self.controls.append((self.getpos()[0], tag, a.get("id"), in_label or bool(a.get("aria-label") or a.get("aria-labelledby"))))

        # automatické uzavření volitelných konců (p před blokem, li před li apod.)
        if self.stack and self.stack[-1][0] == "p" and tag in BLOCK:
            self.stack.pop()
        if tag in ("li", "dt", "dd", "option", "tr", "td", "th") and self.stack and self.stack[-1][0] in ({tag} | ({"dt", "dd"} if tag in ("dt", "dd") else set()) | ({"td", "th"} if tag in ("td", "th") else set())):
            self.stack.pop()

        parent = self.stack[-1][0] if self.stack else None
        if parent in CHILDREN and tag not in CHILDREN[parent]:
            self.err(f"<{tag}> nesmí být přímo v <{parent}>")
        if tag in INTERACTIVE - {"label"} or (tag == "label"):
            for t, _ in self.stack:
                if t in ("a", "button") and tag in INTERACTIVE:
                    self.err(f"interaktivní <{tag}> uvnitř <{t}>")
                    break
        if parent == "p" and tag in BLOCK:
            self.err(f"blokový <{tag}> uvnitř <p>")
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6") and any(t in ("h1", "h2", "h3", "h4", "h5", "h6") for t, _ in self.stack):
            self.err(f"<{tag}> uvnitř jiného nadpisu")
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1][0] == tag:
            self.stack.pop()

    def handle_endtag(self, tag):
        if tag in VOID:
            self.err(f"koncová značka </{tag}> u prázdného prvku")
            return
        open_tags = [t for t, _ in self.stack]
        if tag not in open_tags:
            self.err(f"</{tag}> bez otevřené značky")
            return
        while self.stack:
            t, line = self.stack.pop()
            if t == tag:
                return
            if t not in OPTIONAL_END:
                self.err(f"<{t}> z řádku {line} není uzavřená před </{tag}>")

    def close(self):
        super().close()
        for t, line in self.stack:
            if t not in OPTIONAL_END | {"html", "body", "head"}:
                self.errors.append(f"řádek {line}: <{t}> není uzavřená")
        for line, kind, i in self.refs:
            if i not in self.ids:
                self.errors.append(f"řádek {line}: {kind} odkazuje na neexistující id „{i}“")
        for line, tag, cid, labelled in self.controls:
            if not labelled and cid not in self.label_for:
                self.errors.append(f"řádek {line}: <{tag}> nemá popisek (label)")


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "web")
    files = sorted(root.rglob("*.html"))
    bad = 0
    for f in files:
        text = f.read_text(encoding="utf-8")
        c = Checker()
        if not text.lstrip().lower().startswith("<!doctype html>"):
            c.errors.append("chybí <!DOCTYPE html>")
        c.feed(text)
        c.close()
        if c.errors:
            bad += 1
            print(f"{f.relative_to(root)}:")
            for e in c.errors[:25]:
                print("  " + e)
    print(f"Zkontrolováno {len(files)} stránek, s chybou {bad}.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
