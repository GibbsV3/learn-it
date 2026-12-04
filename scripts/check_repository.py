import argparse
import os
import posixpath
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from unicodedata import category
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
DOCS = PurePosixPath("docs")
INDEX = DOCS / "README.md"
HEADING_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6"}


class MarkdownPage(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.links = set()
        self.anchors = set()
        self._heading_anchors = set()
        self._heading = None
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if anchor := attributes.get("id"):
            self.anchors.add(anchor)
        if tag == "a":
            if (target := attributes.get("href")) is not None:
                self.links.add(target)
            if anchor := attributes.get("name"):
                self.anchors.add(anchor)
        if tag in HEADING_TAGS:
            self._heading = []

    def handle_data(self, data):
        if self._heading is not None:
            self._heading.append(data)

    def handle_endtag(self, tag):
        if tag in HEADING_TAGS and self._heading is not None:
            title = "".join(self._heading).strip().lower()
            slug = "".join(
                character
                for character in title
                if character in " -" or category(character).startswith(("L", "M", "N", "Pc"))
            ).replace(" ", "-")
            anchor = slug
            suffix = 1
            while anchor in self._heading_anchors:
                anchor = f"{slug}-{suffix}"
                suffix += 1
            self._heading_anchors.add(anchor)
            self.anchors.add(anchor)
            self._heading = None


def repository_files():
    listing = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
    )
    paths = {PurePosixPath(os.fsdecode(name)) for name in listing.split(b"\0") if name}
    return {path for path in paths if (ROOT / path).is_file()}


def report(summary, problems):
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print(summary)
    return 0


def check_python_syntax(files):
    problems = []
    python_files = sorted(path for path in files if path.suffix == ".py")
    for path in python_files:
        try:
            compile((ROOT / path).read_bytes(), str(path), "exec", dont_inherit=True)
        except SyntaxError as error:
            problems.append(f"{path}:{error.lineno}: {error.msg}")
    return report(f"Compiled {len(python_files)} Python files.", problems)


def local_link(page, target):
    url = urlsplit(target)
    if url.scheme or url.netloc:
        return None

    link_path = unquote(url.path)
    if link_path.startswith("/"):
        path = PurePosixPath(posixpath.normpath(link_path).lstrip("/"))
    elif link_path:
        path = PurePosixPath(posixpath.normpath(page.parent / link_path))
    else:
        path = page
    return path, unquote(url.fragment)


def check_markdown(files, check):
    parser = MarkdownIt("commonmark").enable(["table", "strikethrough"])
    pages = {
        path: MarkdownPage(parser.render((ROOT / path).read_text(encoding="utf-8-sig")))
        for path in sorted(files)
        if path.suffix.lower() in {".md", ".markdown"}
    }
    directories = {parent for path in files for parent in path.parents}
    links = {page: set() for page in pages}
    problems = []
    link_count = 0
    for page, markdown in pages.items():
        for target in sorted(markdown.links):
            try:
                resolved = local_link(page, target)
            except ValueError:
                problems.append(f"{page}: invalid link {target!r}")
                continue
            if resolved is None:
                continue
            link_count += 1
            destination, fragment = resolved
            if destination in directories:
                destination_readme = destination / "README.md"
                if destination_readme in pages:
                    destination = destination_readme
            if destination not in files and destination not in directories:
                problems.append(f"{page}: missing target for {target!r}. Check the path and filename case.")
                continue
            if destination in pages:
                links[page].add(destination)
                if fragment and fragment not in pages[destination].anchors:
                    problems.append(f"{page}: missing heading or anchor for {target!r}")

    if check == "links":
        return report(f"Checked {link_count} internal links across {len(pages)} Markdown files.", problems)
    return check_index_coverage(links)


def check_index_coverage(links):
    knowledge_base = {path for path in links if path.is_relative_to(DOCS)}
    if INDEX not in knowledge_base:
        return report("", [f"{INDEX}: the knowledge-base index is missing."])

    reachable = set()
    pending = [INDEX]
    while pending:
        page = pending.pop()
        if page in reachable:
            continue
        reachable.add(page)
        pending.extend((links[page] & knowledge_base) - reachable)

    problems = [
        f"{page}: add a link from {INDEX} or a page reachable from it."
        for page in sorted(knowledge_base - reachable)
    ]
    return report(f"All {len(knowledge_base)} knowledge-base pages are reachable from {INDEX}.", problems)


def main():
    parser = argparse.ArgumentParser(description="Check Python syntax or repository documentation.")
    parser.add_argument("check", choices=("syntax", "links", "index"))
    check = parser.parse_args().check
    files = repository_files()
    if check == "syntax":
        return check_python_syntax(files)
    return check_markdown(files, check)


if __name__ == "__main__":
    sys.exit(main())
