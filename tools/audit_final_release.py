"""Cross-check final catalogue, links, fixed release bytes and optional loopback Pages routes."""

import argparse
from collections import Counter
from hashlib import sha256
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
from threading import Thread
from urllib.parse import unquote, urlsplit
from urllib.request import ProxyHandler, build_opener

from build_catalogue import ROOT, read
from verify_discoverability import resolved_path


def verify_statements(index):
    """Compare each printed record, not just a substring anywhere in the catalogue."""
    md = read("THEOREMS.md")
    tex = read("THEOREMS.tex")
    assert tex == read("docs/THEOREMS.tex")
    assert read("CITATIONS.bib") == read("docs/citations.bib")
    md_blocks = dict(re.findall(r"^### (P[123]-[TS]\d{2})\n(.*?)(?=^## |\Z|^### )", md, re.M | re.S))
    tex_blocks = dict(re.findall(r"\\section\*\{(P[123]-[TS]\d{2}) --- [^\n]+\n(.*?)(?=\\section\*|\\end\{document\})",
                                 tex, re.S))
    rows = json.loads(read("metadata/theorem-registry.json"))
    claims = index["theorems"]
    assert len(claims) == 22 and len(md_blocks) == len(tex_blocks) == 22
    assert Counter(c["kind"] for c in claims) == {"main": 10, "supporting": 12}
    assert len({row["id"] for row in rows}) == 22
    label_count = 0
    macros = {r"\F": r"\mathbb{F}", r"\Q": r"\mathbb{Q}", r"\Z": r"\mathbb{Z}",
              r"\gdeg": "r", r"\Disc": r"\operatorname{Disc}", r"\Tr": r"\operatorname{Tr}"}
    for c, row in zip(claims, rows):
        ident = c["id"]
        assert ident == row["id"], ident
        assert c["status"] == "preprint-written-proof" and c["independent_validation"] == "not-established-by-this-audit", ident
        assert c["full_formalization"] is False and c["external_peer_review"] is False, ident
        assert c["anchor"] == ident.lower(), ident
        assert row["number"] == c["paper_number"] and c["release"] == index["release"], ident
        loc = c["statement_location"]
        if row["label"]:
            lines = read(loc["path"]).splitlines()
            label = r"\label{" + row["label"] + "}"
            assert label in lines[loc["line"] - 1], ident
            block = "\n".join(lines[loc["line"]:])
            end = re.search(r"\\end\{(theorem|lemma|corollary|proposition)\}", block)
            assert end, ident
            body = block[:end.start()].strip()
            for old, new in macros.items():
                body = re.sub(re.escape(old) + r"(?![A-Za-z])", lambda _: new, body)
            assert body == c["statement_tex"], ident
            label_count += 1
        else:
            assert ident in {"P2-S01", "P3-S02"} and c["statement_tex"] == row["statement"], ident
            assert c["scope_note"], ident
        for string in (c["statement_tex"], c["context_tex"]):
            if string:
                md_math = (string.replace(r"\(", "$").replace(r"\)", "$")
                           .replace(r"\[", "$$").replace(r"\]", "$$"))
                assert md_math in md_blocks[ident], ident
                assert string in tex_blocks[ident], ident
        assert row["sections"] == c["proof_section"], ident
        for lookup, (name, marker) in zip(c["proof_locations"], row["proof"]):
            path = lookup["path"]
            assert path.endswith("/" + name), ident
            lines = read(path).splitlines()
            line = lookup["line"] - 1
            assert "\n".join(lines[line:]).startswith(marker), (ident, path, line + 1)
            assert f"]({path}#L{line+1})" in md_blocks[ident], ident
            assert f"/{path}#L{line+1}" in tex_blocks[ident], ident
    assert label_count == 20
    return label_count


def verify_links(index):
    checked = 0
    evidence = json.loads(read("release/PUBLISHED-BASELINE.json"))
    pinned = index["path_base"]
    assert pinned == "https://github.com/" + evidence["repository"] + "/blob/" + evidence["tag"] + "/"
    for p in ROOT.rglob("*.md"):
        source = p.read_text("utf-8")
        links = re.findall(r"\]\(([^ )]+)\)", source)
        links += re.findall(r"^\[[^\]\n]+\]:\s+(\S+)", source, re.M)
        for link in links:
            if link.startswith(pinned):
                normalized = (ROOT / unquote(urlsplit(link[len(pinned):]).path)).resolve()
                assert normalized.is_relative_to(ROOT) and normalized.is_file(), link
                frag = urlsplit(link).fragment
                if frag.startswith("L"):
                    assert 1 <= int(frag[1:]) <= len(normalized.read_text("utf-8").splitlines()), link
                checked += 1
                continue
            if urlsplit(link).scheme:
                continue
            base = ROOT / "docs" if p.is_relative_to(ROOT / "docs") else ROOT
            dest, fragment = resolved_path(p, link, base)
            if fragment and dest.suffix == ".md":
                headings = re.findall(r"^#+ (.+)$", dest.read_text("utf-8"), re.M)
                anchors = {re.sub(r"[^\w-]+", "-", h.lower()).strip("-") for h in headings}
                assert fragment in anchors, (p, link)
            if fragment.startswith("L") and dest.suffix == ".tex":
                assert 1 <= int(fragment[1:]) <= len(dest.read_text("utf-8").splitlines()), link
            checked += 1
    return checked


def verify_assets(index):
    evidence = json.loads(read("release/PUBLISHED-BASELINE.json"))
    assets = {a["asset"]: a for a in evidence["assets"] if "file" in a}
    for p in index["papers"]:
        saved = assets[p["asset"]]
        assert saved["anonymous_download_http_status"] == 200
        pid = p["id"]
        first = (ROOT / saved["file"]).read_bytes()
        second = (ROOT / "docs" / "papers" / pid / f"{pid}.pdf").read_bytes()
        assert first == second and sha256(first).hexdigest() == saved["sha256"], pid
        deposit = json.loads(read(f"metadata/zenodo/{pid}.json"))
        assert deposit["file"]["sha256"] == saved["sha256"], pid
        url = (f"https://github.com/{evidence['repository']}/releases/download/"
               f"{evidence['tag']}/{p['asset']}")
        assert deposit["same_version_url"] == url and url in read("CITATIONS.bib"), pid


class PagesPreview(SimpleHTTPRequestHandler):
    prefix = "/schroeder-polynomials-research/"

    def __init__(self, *args):
        super().__init__(*args, directory=str(ROOT / "docs"))

    def do_GET(self):
        if not self.path.startswith(self.prefix):
            self.send_error(404)
            return
        self.path = "/" + self.path[len(self.prefix):]
        super().do_GET()

    def log_message(self, *_args):
        pass


def verify_http():
    opener = build_opener(ProxyHandler({}))
    with ThreadingHTTPServer(("127.0.0.1", 0), PagesPreview) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        origin = f"http://127.0.0.1:{server.server_port}{PagesPreview.prefix}"
        routes = [("", "text/html"), ("theorems/", "text/html"),
                  ("sitemap.xml", "application/xml"), ("theorems.json", "application/json")]
        for n in range(1, 4):
            routes.extend([(f"papers/paper{n}/", "text/html"),
                           (f"papers/paper{n}/paper{n}.pdf", "application/pdf")])
        try:
            for route, mime in routes:
                with opener.open(origin + route, timeout=5) as response:
                    allowed_types = {mime, 'text/xml'} if mime == 'application/xml' else {mime}
                    assert response.status == 200 and response.headers.get_content_type() in allowed_types, route
                    assert not response.headers.get("X-Robots-Tag"), route
                    if mime == "application/pdf":
                        assert response.read().startswith(b"%PDF-"), route
        finally:
            server.shutdown()
            thread.join()
    print(f"Loopback project path: {len(routes)} HTTP and content-type checks passed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--http", action="store_true", help="test a localhost-only Pages simulation")
    args = parser.parse_args()
    index = json.loads(read("docs/theorems.json"))
    label_count = verify_statements(index)
    links = verify_links(index)
    verify_assets(index)
    if args.http:
        verify_http()
    print(f"{label_count} labelled statements and two unnumbered entries checked across formats.")
    print(f"{links} Markdown source and anchor link occurrences checked. Three fixed release digests match.")


if __name__ == "__main__":
    main()
