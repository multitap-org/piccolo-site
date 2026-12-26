#!/usr/bin/env python3
"""Builds the docs from their markdown pages.

    tools/make-docs.py

Reads   docs/src/<section>/index.md      the section's own page
        docs/src/<section>/<slug>.md     one page of the section
Writes  docs/index.html                  the front page, a card per section
        docs/<section>/index.html
        docs/<section>/<slug>/index.html

The sections are in SECTIONS below, in the order they show. A page starts
with a small header, then the text in markdown:

    ---
    title: Getting started
    summary: One line for the section's list and link previews.
    order: 10
    ---

    The text.

The pages of a section sort by order, then by name. Links between pages are
relative folders: ../controls/ from a page, controls/ from the section's
index.md. Pictures go in docs/img/ and a page links them as ../../img/name.png
(from a section's index.md, ../img/name.png).

The pages are committed: the server only serves this repo as it is. CI
(check.yml) runs this script and fails when its output differs from what was
pushed. Run it before tools/make-blog.py, which lists these pages in
sitemap.xml.

Needs python-markdown (apt: python3-markdown; CI pins the version with pip).
"""

import html
import os
import re
import shutil
import sys

import markdown

SITE_URL = "https://get-piccolo.app"
DOCS_TITLE = "piccolo's docs"
DOCS_DESCRIPTION = "How to use piccolo, and how its libretro cores differ from upstream."

# (folder, name in the nav and on the front page)
SECTIONS = [
    ("guide", "User guide"),
    ("cores", "Cores"),
]

# Folders under docs/ that are sources. Every other folder there is
# generated and is rebuilt from nothing on each run.
SOURCE_FOLDERS = ["src", "img"]

PAGE_NAME = re.compile(r"^([a-z0-9][a-z0-9-]*)\.md$")


def fail(message):
    print("make-docs: " + message, file=sys.stderr)
    sys.exit(1)


def read_text(path):
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def write_text(path, text):
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        file.write(text)


def page_split_header(path, text):
    """Returns (fields, markdown text) of a page file."""
    lines = text.split("\n")
    if len(lines) == 0 or lines[0].strip() != "---":
        fail(path + ": the first line must be ---")
    fields = {}
    index = 1
    while index < len(lines) and lines[index].strip() != "---":
        line = lines[index].strip()
        index += 1
        if line == "":
            continue
        colon = line.find(":")
        if colon < 0:
            fail(path + ": header line without a colon: " + line)
        fields[line[:colon].strip()] = line[colon + 1:].strip()
    if index == len(lines):
        fail(path + ": the header has no closing ---")
    body = "\n".join(lines[index + 1:])
    return fields, body


def page_load(path, slug):
    fields, body = page_split_header(path, read_text(path))
    if fields.get("title", "") == "":
        fail(path + ": the header needs a title")
    order_text = fields.get("order", "100")
    if not re.match(r"^-?\d+$", order_text):
        fail(path + ": order must be a whole number")
    # A new converter per page: footnote numbers and the like start over.
    converter = markdown.Markdown(extensions=["extra", "toc"], output_format="html")
    return {
        "slug": slug,
        "title": fields["title"],
        "summary": fields.get("summary", ""),
        "order": int(order_text),
        "html": converter.convert(body),
    }


def section_load(src_dir, folder, name):
    section_dir = os.path.join(src_dir, folder)
    index_path = os.path.join(section_dir, "index.md")
    if not os.path.isfile(index_path):
        fail(index_path + ": every section needs an index.md")
    pages = []
    for file_name in sorted(os.listdir(section_dir)):
        if not file_name.endswith(".md") or file_name == "index.md":
            continue
        match = PAGE_NAME.match(file_name)
        if match is None:
            fail(os.path.join(section_dir, file_name) + ": name it slug.md (lowercase letters, digits, dashes)")
        pages.append(page_load(os.path.join(section_dir, file_name), match.group(1)))
    pages.sort(key=page_sort_key)
    return {
        "folder": folder,
        "name": name,
        "index": page_load(index_path, ""),
        "pages": pages,
    }


def page_sort_key(page):
    return (page["order"], page["slug"])


def page_render(template, values):
    """Fills {{name}} in the template. The content goes in last, so a page
    that happens to contain {{title}} is left alone."""
    page = template
    for name in values:
        if name != "content":
            page = page.replace("{{" + name + "}}", values[name])
    page = page.replace("{{content}}", values["content"])
    return page


def nav_html(sections, root, current_folder, current_slug):
    """The nav at the left. root is the way back to docs/ from the page.
    current_slug is "" on a section's own page and None on the front page."""
    text = ""
    for section in sections:
        here = section["folder"] == current_folder and current_slug == ""
        current = ' aria-current="page"' if here else ""
        text += ('<p class="label"><a href="' + root + section["folder"] + '/"' + current + ">"
                 + html.escape(section["name"]) + "</a></p>\n")
        if len(section["pages"]) == 0:
            continue
        text += "<ul>\n"
        for page in section["pages"]:
            current = ""
            if section["folder"] == current_folder and page["slug"] == current_slug:
                current = ' aria-current="page"'
            text += ('<li><a href="' + root + section["folder"] + "/" + page["slug"] + '/"' + current + ">"
                     + html.escape(page["title"]) + "</a></li>\n")
        text += "</ul>\n"
    return text.rstrip("\n")


def page_html(template, header, footer, sections, section, page):
    if page["slug"] == "":
        depth = 2
        crumbs = '<p class="label docs-crumbs"><a href="../">Docs</a></p>\n'
        path = "/docs/" + section["folder"] + "/"
    else:
        depth = 3
        crumbs = ('<p class="label docs-crumbs"><a href="../../">Docs</a> / <a href="../">'
                  + html.escape(section["name"]) + "</a></p>\n")
        path = "/docs/" + section["folder"] + "/" + page["slug"] + "/"
    root = "../" * depth
    docs_root = "../" * (depth - 1)
    content = (
        '<article>\n'
        + crumbs
        + "<h1>" + html.escape(page["title"]) + "</h1>\n"
        + page["html"] + "\n"
        + "</article>"
    )
    description = page["summary"]
    if description == "":
        description = DOCS_DESCRIPTION
    return page_render(template, {
        "title": html.escape(page["title"]) + " | " + html.escape(DOCS_TITLE),
        "description": html.escape(description),
        "url": SITE_URL + path,
        "root": root,
        "header": header,
        "footer": footer,
        "nav": nav_html(sections, docs_root, section["folder"], page["slug"]),
        "content": content,
    })


def front_html(template, header, footer, sections):
    content = (
        "<h1>Docs</h1>\n"
        "<p>" + html.escape(DOCS_DESCRIPTION) + "</p>\n"
        '<div class="docs-sections">\n'
    )
    for section in sections:
        content += (
            '<div class="card">\n'
            '<h2><a href="' + section["folder"] + '/">' + html.escape(section["name"]) + "</a></h2>\n"
            "<p>" + html.escape(section["index"]["summary"]) + "</p>\n"
            "</div>\n"
        )
    content += "</div>"
    return page_render(template, {
        "title": html.escape(DOCS_TITLE),
        "description": html.escape(DOCS_DESCRIPTION),
        "url": SITE_URL + "/docs/",
        "root": "../",
        "header": header,
        "footer": footer,
        "nav": nav_html(sections, "", None, None),
        "content": content,
    })


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    docs_dir = os.path.join(root, "docs")
    src_dir = os.path.join(docs_dir, "src")
    if not os.path.isdir(src_dir):
        fail("no docs/src folder in " + root)

    template = read_text(os.path.join(root, "tools", "docs-page.html"))
    header = read_text(os.path.join(root, "assets", "v1", "sites-header.html")).rstrip("\n")
    footer = read_text(os.path.join(root, "assets", "v1", "sites-footer.html")).rstrip("\n")

    sections = []
    for folder, name in SECTIONS:
        sections.append(section_load(src_dir, folder, name))

    for name in sorted(os.listdir(docs_dir)):
        path = os.path.join(docs_dir, name)
        if os.path.isdir(path) and name not in SOURCE_FOLDERS:
            shutil.rmtree(path)

    count = 1
    write_text(os.path.join(docs_dir, "index.html"), front_html(template, header, footer, sections))
    for section in sections:
        out_dir = os.path.join(docs_dir, section["folder"])
        write_text(os.path.join(out_dir, "index.html"),
                   page_html(template, header, footer, sections, section, section["index"]))
        count += 1
        for page in section["pages"]:
            write_text(os.path.join(out_dir, page["slug"], "index.html"),
                       page_html(template, header, footer, sections, section, page))
            count += 1

    print("make-docs: %d page(s)" % count)


main()
