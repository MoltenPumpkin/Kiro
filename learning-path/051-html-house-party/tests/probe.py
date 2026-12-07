"""
probe.py: looks inside your HTML and CSS files so the example cases can
check them. You don't need to edit this.

HTML functions read index.html (or the file you name):
  outline()        landmark elements and headings in order, like "nav" or "section#rsvp"
  count(tag)       how many <tag> elements there are
  texts(tag)       the text inside each <tag>, spaces tidied
  links()          every <a> as [text, href]
  head()           lang, charset, title, viewport and stylesheets
  attrs(tag, name) the `name` attribute of each <tag> (None where missing)
  missing_alt()    how many <img> have no alt text
  broken_links()   "#id" links with no element of that id
  duplicate_ids()  ids used more than once
  unclosed()       elements that were opened but never closed

CSS functions read styles.css (or the file you name):
  value(selector, property)    the value set for it ("" if none); with
                               media="..." only inside that @media rule
  variables(selector)          the custom properties (--name) it sets
  raw_colors()                 colors written outside custom properties
  rules_using(property)        selectors that set this property
  selectors()                  every selector, in order
"""

import os
import pathlib
import re
from html.parser import HTMLParser

FOLDER = pathlib.Path(os.environ.get("KIRO_LP_TARGET") or
                      pathlib.Path(__file__).resolve().parent.parent / "starter")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "source", "track", "wbr"}
LANDMARKS = {"header", "nav", "main", "section", "article", "aside", "footer",
             "h1", "h2", "h3", "h4", "h5", "h6"}


# ---- HTML ---------------------------------------------------------------------

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.elements = []      # {"tag", "attrs", "text"}
        self.open = []          # indexes of elements still open
        self.problems = []

    def handle_starttag(self, tag, attrs):
        self.elements.append({"tag": tag, "attrs": dict(attrs), "text": ""})
        if tag not in VOID:
            self.open.append(len(self.elements) - 1)

    def handle_startendtag(self, tag, attrs):
        self.elements.append({"tag": tag, "attrs": dict(attrs), "text": ""})

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.open and self.elements[self.open[-1]]["tag"] == tag:
            self.open.pop()
            return
        # Closed out of order: report the elements skipped over.
        for position in range(len(self.open) - 1, -1, -1):
            if self.elements[self.open[position]]["tag"] == tag:
                for index in self.open[position + 1:]:
                    self.problems.append(self.elements[index]["tag"])
                del self.open[position:]
                return
        self.problems.append("/" + tag)

    def handle_data(self, data):
        for index in self.open:
            self.elements[index]["text"] += data


def page(name="index.html"):
    parser = Page()
    parser.feed((FOLDER / name).read_text(encoding="utf-8"))
    parser.close()
    return parser


def tidy(text):
    return " ".join(text.split())


def outline(name="index.html"):
    found = []
    for element in page(name).elements:
        if element["tag"] in LANDMARKS:
            element_id = element["attrs"].get("id")
            found.append(element["tag"] + (f"#{element_id}" if element_id else ""))
    return found


def count(tag, name="index.html"):
    return sum(1 for element in page(name).elements if element["tag"] == tag)


def texts(tag, name="index.html"):
    return [tidy(element["text"]) for element in page(name).elements if element["tag"] == tag]


def attrs(tag, attribute, name="index.html"):
    return [element["attrs"].get(attribute) for element in page(name).elements if element["tag"] == tag]


def links(name="index.html"):
    return [[tidy(element["text"]), element["attrs"].get("href")]
            for element in page(name).elements if element["tag"] == "a"]


def head(name="index.html"):
    elements = page(name).elements
    info = {"lang": None, "charset": None, "title": None, "viewport": False, "stylesheets": []}
    for element in elements:
        a = element["attrs"]
        if element["tag"] == "html":
            info["lang"] = a.get("lang")
        elif element["tag"] == "meta" and "charset" in a:
            info["charset"] = (a["charset"] or "").lower()
        elif element["tag"] == "meta" and a.get("name") == "viewport":
            info["viewport"] = True
        elif element["tag"] == "title":
            info["title"] = tidy(element["text"])
        elif element["tag"] == "link" and a.get("rel") == "stylesheet":
            info["stylesheets"].append(a.get("href"))
    return info


def missing_alt(name="index.html"):
    return sum(1 for element in page(name).elements
               if element["tag"] == "img" and not (element["attrs"].get("alt") or "").strip())


def broken_links(name="index.html"):
    elements = page(name).elements
    ids = {element["attrs"].get("id") for element in elements}
    return [element["attrs"]["href"] for element in elements
            if element["tag"] == "a" and (element["attrs"].get("href") or "").startswith("#")
            and element["attrs"]["href"][1:] not in ids]


def duplicate_ids(name="index.html"):
    seen, twice = set(), []
    for element in page(name).elements:
        element_id = element["attrs"].get("id")
        if element_id in seen and element_id not in twice:
            twice.append(element_id)
        seen.add(element_id)
    return [i for i in twice if i is not None]


def unclosed(name="index.html"):
    parser = page(name)
    left_open = [parser.elements[i]["tag"] for i in parser.open if parser.elements[i]["tag"] not in ("html", "body", "head")]
    return parser.problems + left_open


# ---- CSS ----------------------------------------------------------------------

def rules(name="styles.css"):
    """[(media or None, selector, {property: value})], one per selector."""
    text = re.sub(r"/\*.*?\*/", "", (FOLDER / name).read_text(encoding="utf-8"), flags=re.S)
    found = []

    def parse(block, media):
        position = 0
        while True:
            start = block.find("{", position)
            if start == -1:
                return
            head_text = block[position:start].strip()
            depth, end = 1, start + 1
            while depth and end < len(block):
                depth += {"{": 1, "}": -1}.get(block[end], 0)
                end += 1
            body = block[start + 1:end - 1]
            if head_text.startswith("@media"):
                parse(body, tidy(head_text[len("@media"):]))
            elif not head_text.startswith("@"):
                declarations = {}
                for part in body.split(";"):
                    if ":" in part:
                        prop, value = part.split(":", 1)
                        declarations[prop.strip().lower()] = tidy(value)
                for selector in head_text.split(","):
                    found.append((media, tidy(selector), declarations))
            position = end

    parse(text, None)
    return found


def value(selector, prop, media=None, name="styles.css"):
    result = ""
    for rule_media, rule_selector, declarations in rules(name):
        if rule_selector == selector and rule_media == media and prop in declarations:
            result = declarations[prop]
    return result


def variables(selector, media=None, name="styles.css"):
    found = {}
    for rule_media, rule_selector, declarations in rules(name):
        if rule_selector == selector and rule_media == media:
            found.update({k: v for k, v in declarations.items() if k.startswith("--")})
    return found


COLOR = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgb|rgba|hsl|hsla)\([^)]*\)")


def raw_colors(name="styles.css"):
    """Colors written directly in ordinary properties (not in --variables)."""
    found = []
    for _media, selector, declarations in rules(name):
        for prop, val in declarations.items():
            if not prop.startswith("--"):
                found += [f"{selector} {{ {prop}: {color} }}" for color in COLOR.findall(val)]
    return found


def rules_using(prop, name="styles.css"):
    return [selector for _media, selector, declarations in rules(name) if prop in declarations]


def selectors(name="styles.css"):
    return [selector for _media, selector, _d in rules(name)]
