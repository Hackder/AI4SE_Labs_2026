#!/usr/bin/env python3
"""Convert data/questions.csv (HTML bodies) to plain markdown: questions_to_md.py <csv> > questions.md"""
import csv, html, re, sys
from html.parser import HTMLParser

TITLES = ["Web console (HeraldServlet) with a Spring RuneProvider",
          "Enable/disable a feature per application with the Spring JDBC store",
          "Changing the style of a table in the rendered HTML pages",
          "DB schema not auto-created with Spring Boot + MySQL (BadSqlGrammarException)"]


class ToMd(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.pre, self.href = [], False, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "pre":
            self.pre = True; self.out.append("\n```\n")
        elif tag == "code" and not self.pre:
            self.out.append("`")
        elif tag == "a":
            self.href = a.get("href"); self.out.append("[")
        elif tag == "img":
            self.out.append(f"![{a.get('alt', '')}]({a.get('src', '')})")

    def handle_endtag(self, tag):
        if tag == "pre":
            self.pre = False; self.out.append("```\n\n")
        elif tag == "code" and not self.pre:
            self.out.append("`")
        elif tag == "a":
            self.out.append(f"]({self.href})")
        elif tag == "p":
            self.out.append("\n\n")

    def handle_data(self, data):
        if self.pre or data.strip():
            self.out.append(data if self.pre else re.sub(r"\s+", " ", data))


rows = [r[0] for r in csv.reader(open(sys.argv[1]))][1:]
print("# Questions\n")
for i, body in enumerate(rows, 1):
    p = ToMd(); p.feed(body.strip())
    text = re.sub(r"\n{3,}", "\n\n", "".join(p.out)).strip()
    text = re.sub(r"[ \t]+\n", "\n", text)
    print(f"## Question {i}: {TITLES[i - 1]}\n\n{text}\n")
