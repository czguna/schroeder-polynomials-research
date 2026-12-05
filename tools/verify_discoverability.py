"""Validate the offline catalogue, manuscript metadata and site links."""

from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit
from xml.etree.ElementTree import parse

from build_catalogue import ROOT, read

DOCS = ROOT / "docs"


class SitePage(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = []
        self.meta = {}
        self.authors = []
        self.canonical = None
        self.h1s = 0
        self.current_json = None
        self.structured = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if "href" in attrs:
            self.links.append(attrs["href"])
        if tag == "h1":
            self.h1s += 1
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs["href"]
        if tag == "meta" and "name" in attrs:
            name = attrs["name"]
            if name == "citation_author":
                self.authors.append(attrs["content"])
            elif name in self.meta:
                raise ValueError(f"Duplicate meta tag: {name}")
            else:
                self.meta[name] = attrs["content"]
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.current_json = []

    def handle_data(self, data):
        if self.current_json is not None:
            self.current_json.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.current_json is not None:
            self.structured.append(json.loads("".join(self.current_json)))
            self.current_json = None


def resolved_path(source, link, boundary):
    uri = urlsplit(link)
    if uri.scheme or uri.netloc:
        if uri.scheme != "https":
            raise ValueError(f"Unsupported link in {source.name}: {link}")
        return None, ""
    path = (source.parent / unquote(uri.path)).resolve() if uri.path else source
    if not path.is_relative_to(boundary) or not path.exists():
        raise ValueError(f"Broken link in {source.relative_to(ROOT)}: {link}")
    if path.is_dir():
        path /= "index.html"
        if not path.is_file():
            raise ValueError(f"Missing index for {link}")
    return path, unquote(uri.fragment)


def validate_markdown():
    paths = ["AGENTS.md", "OPEN_PROBLEMS.md", "FAILED_APPROACHES.md", "RESEARCH_INDEX.md",
             "THEOREMS.md", "DISCOVERABILITY.md", "README.md", "README.zh-CN.md",
             "docs/THEOREMS.md", "metadata/zenodo/README.md"]
    for name in paths:
        source = ROOT / name
        for link in re.findall(r"\]\(([^ )]+)\)", read(name)):
            boundary = DOCS if source.is_relative_to(DOCS) else ROOT
            path, anchor = resolved_path(source, link, boundary)
            if path is None or not anchor or path.suffix != ".md":
                continue
            text = path.read_text("utf-8")
            headings = re.findall(r"^#+ (.+)$", text, re.MULTILINE)
            anchors = {re.sub(r"[^\w-]+", "-", title.lower()).strip("-") for title in headings}
            if anchor not in anchors:
                raise ValueError(f"Missing Markdown anchor in {name}: {link}")


def validate_theorems(index, site):
    records = index["theorems"]
    by_paper = Counter(r["paper"] for r in records if r["kind"] == "main")
    if by_paper != {"paper1": 5, "paper2": 3, "paper3": 2}:
        raise ValueError(f"Unexpected main theorem coverage: {by_paper}")
    cited = {(row["source"], row["label"], row["id"][1]) for row in
             json.loads(read("metadata/theorem-registry.json")) if "-T" in row["id"]}
    published = {
        (path.name, label, path.parent.name[-1])
        for path in (ROOT / "papers").glob("*/*.tex")
        for label in re.findall(r"\\begin\{theorem\}\s*\\label\{([^}]+)\}", path.read_text("utf-8"))
    }
    if cited != published:
        raise ValueError("The main theorem registry differs from the numbered manuscript theorems.")
    ids = re.findall(r"^### (P[123]-[TS]\d{2})$", read("THEOREMS.md"), re.MULTILINE)
    if ids != [r["id"] for r in records] or len(ids) != len(set(ids)):
        raise ValueError("Missing or duplicate stable theorem ID in Markdown")
    tex = read("THEOREMS.tex")
    for rec in records:
        if rec["anchor"] not in site.ids or rec["statement_tex"] not in tex:
            raise ValueError(f"Missing theorem statement or page anchor: {rec['id']}")
        for loc in [rec["statement_location"], *rec["proof_locations"]]:
            if not 1 <= loc["line"] <= len(read(loc["path"]).splitlines()):
                raise ValueError(f"Out-of-range proof location: {loc}")


def validate_site(catalog, index):
    pages = {p: SitePage(p.read_text("utf-8")) for p in sorted(DOCS.rglob("*.html"))}
    if len(pages) != 5:
        raise ValueError(f"Expected 5 site pages, found {len(pages)}")
    for path, page in pages.items():
        if page.h1s != 1 or len(page.ids) != len(set(page.ids)):
            raise ValueError(f"Invalid headings or duplicate IDs in {path.name}")
        for href in page.links:
            target, anchor = resolved_path(path, href, DOCS)
            if target in pages and anchor and anchor not in pages[target].ids:
                raise ValueError(f"Unknown section {anchor} in {target.name}")
    actual_urls = {item.text for item in parse(DOCS / "sitemap.xml").findall(".//{*}loc")}
    if actual_urls != {p.canonical for p in pages.values()}:
        raise ValueError("Sitemap does not match the canonical page URLs")
    for p in catalog["papers"]:
        pid = p["id"]
        page = pages[DOCS / "papers" / pid / "index.html"]
        expected_pdf = catalog["planned_pages"] + f"papers/{pid}/{pid}.pdf"
        tags = page.meta
        if tags.get("citation_title") != p["title"] or tags.get("citation_pdf_url") != expected_pdf:
            raise ValueError(f"Incorrect citation metadata: {pid}")
        if page.authors != [a["name"] for a in p["authors"]] or tags.get("citation_doi") != p["doi"]:
            raise ValueError(f"Paper identifying metadata differs from the catalogue: {pid}")
        if len(page.structured) != 1 or page.structured[0].get("abstract") != p["abstract"]:
            raise ValueError(f"Incorrect abstract metadata: {pid}")
        pdf = (DOCS / "papers" / pid / f"{pid}.pdf").read_bytes()
        if not pdf.startswith(b"%PDF-") or pdf != (ROOT / f"papers/{pid}/{pid}.pdf").read_bytes():
            raise ValueError(f"Site PDF differs from the frozen manuscript: {pid}")
        deposit = json.loads(read(f"metadata/zenodo/{pid}.json"))
        if deposit["file"]["sha256"] != sha256(pdf).hexdigest():
            raise ValueError(f"Incorrect deposit PDF digest: {pid}")
        if (deposit["creators"], deposit["license"], deposit["doi"]) != (p["authors"], p["license"], p["doi"]):
            raise ValueError(f"Deposit identifying metadata differs from the catalogue: {pid}")
        if f"@misc{{{p['citation_key']}," not in read("CITATIONS.bib"):
            raise ValueError(f"Missing BibTeX entry: {pid}")
    validate_theorems(index, pages[DOCS / "theorems/index.html"])


def main():
    for script in ("build_catalogue.py", "build_pages.py"):
        subprocess.run([sys.executable, "-B", str(ROOT / "tools" / script), "--check"], check=True)
    catalog = json.loads(read("metadata/papers.json"))
    index = json.loads(read("docs/theorems.json"))
    validate_markdown()
    validate_site(catalog, index)
    print("Checked theorem IDs and proof locators, static pages and links, citations, three PDF digests and deposit metadata.")


if __name__ == "__main__":
    main()
