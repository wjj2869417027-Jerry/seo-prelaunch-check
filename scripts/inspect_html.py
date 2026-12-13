"""Extract SEO metadata from a local HTML source document."""

import argparse
import json
from html.parser import HTMLParser
from pathlib import Path


class MetadataParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = {key: [] for key in (
            "title", "h1", "description", "robots", "googlebot", "canonical", "hreflang"
        )}
        self.capture = None
        self.fragments = []
        self.template_depth = 0
        self.in_head = False

    def handle_starttag(self, tag, attrs):
        if tag == "template":
            self.template_depth += 1
        if self.template_depth:
            return
        attributes = dict((key, value or "") for key, value in attrs)
        if tag == "head":
            self.in_head = True
        elif tag == "body":
            self.in_head = False
        if tag == "h1" or (tag == "title" and self.in_head):
            self.capture = tag
            self.fragments = []
        if tag == "meta":
            name = attributes.get("name", "").strip().lower()
            if name in ("description", "robots", "googlebot"):
                self.values[name].append(attributes.get("content", ""))
        if tag == "link":
            rel = attributes.get("rel", "").lower().split()
            href = attributes.get("href", "")
            if "canonical" in rel:
                self.values["canonical"].append(href)
            if "alternate" in rel and "hreflang" in attributes:
                self.values["hreflang"].append({"lang": attributes["hreflang"], "href": href})

    def handle_endtag(self, tag):
        if tag == "template":
            self.template_depth = max(0, self.template_depth - 1)
            return
        if self.template_depth:
            return
        if tag == "head":
            self.in_head = False
        if tag == self.capture:
            self.values[tag].append(" ".join("".join(self.fragments).split()))
            self.capture = None

    def handle_data(self, data):
        if self.capture and not self.template_depth:
            self.fragments.append(data)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=Path)
    cli.add_argument("--encoding", default="utf-8-sig")
    args = cli.parse_args()
    parser = MetadataParser()
    try:
        parser.feed(args.file.read_text(encoding=args.encoding))
        parser.close()
    except (OSError, UnicodeError, LookupError) as error:
        cli.exit(2, f"{error}\n")
    print(json.dumps(parser.values, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
