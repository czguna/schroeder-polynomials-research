"""Render the static project pages. The published PDFs are copied by build_catalogue.py."""

import argparse
from html import escape
import json
from xml.etree.ElementTree import Element, SubElement, tostring

from build_catalogue import json_text, read, records_for, target, version_tree, write_or_check

DESCRIPTION = ("Research on OEIS A006318, Schröder polynomials, finite-field factorization, "
               "Galois groups, irreducible reductions, Frobenius correspondence, and ramification.")


def page(catalog, title, description, route, nav, content, meta=None, structured=None, authors=()):
    tags = {"description": description, **(meta or {})}
    head = "\n".join(f'<meta name="{name}" content="{escape(value, quote=True)}">'
                     for name, value in tags.items())
    for author in authors:
        head += f'\n<meta name="citation_author" content="{escape(author["name"], quote=True)}">'
    if structured:
        data = json_text(structured).replace("<", r"\u003c")
        head += '\n<script type="application/ld+json">\n' + data + "</script>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<link rel="canonical" href="{catalog['planned_pages']}{route}">
<link rel="stylesheet" href="{nav}style.css">
{head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <nav class="wrap" aria-label="Main navigation">
    <a class="brand" href="{nav}index.html">Schröder Polynomials</a>
    <div class="nav-links"><a href="{nav}theorems/index.html">Theorems</a><a href="{catalog['repository']}">GitHub</a></div>
  </nav>
</header>
<main id="main" class="wrap">
{content}
</main>
<footer class="wrap">OEIS A006318 · <a href="{catalog['repository']}/releases/tag/{catalog['release']}">{catalog['release']}</a></footer>
</body>
</html>
"""


def landing(catalog):
    cards = []
    for p in catalog["papers"]:
        stem = f"papers/{p['id']}"
        cards.append(f"""<article class="paper-row">
  <div>
    <h2><a href="{stem}/index.html">{escape(p['title'])}</a></h2>
    <p class="translation" lang="zh-Hans">{escape(p['title_zh'])}</p>
    <p>{escape(p['summary'])}</p>
  </div>
  <a class="file-link" href="{stem}/{p['id']}.pdf" aria-label="PDF of paper {p['id'][-1]}">PDF</a>
</article>""")
    main = f"""<section class="intro">
<p class="eyebrow">OEIS A006318</p>
<h1>Schröder Polynomials</h1>
<p>Three preprint candidates on finite-field factorization, local ramification, and Frobenius orbits. The manuscripts await external peer review. Sun’s quadratic bound for irreducible witnesses remains open.</p>
<p class="actions"><a href="theorems/index.html">Browse theorems</a><a href="citations.bib">BibTeX citations</a><a href="theorems.json">Theorem JSON</a></p>
</section>
<section class="paper-list" aria-label="Preprints">
{''.join(cards)}
</section>
"""
    return page(catalog, "Schröder Polynomials · OEIS A006318", DESCRIPTION, "", "", main)


def article(catalog, paper, records):
    pid = paper["id"]
    route = f"papers/{pid}/"
    pdf = f"{pid}.pdf"
    canonical = catalog["planned_pages"] + route
    pdf_url = canonical + pdf
    title, abstract = paper["title"], paper["abstract"]
    tags = {"citation_title": title, "citation_publication_date": catalog["release_date"].replace("-", "/"),
            "citation_pdf_url": pdf_url, "citation_abstract_html_url": canonical, "citation_language": "en",
            "keywords": ", ".join(paper["keywords"])}
    data = {
        "@context": "https://schema.org", "@type": "ScholarlyArticle",
        "name": title, "headline": title, "abstract": abstract, "inLanguage": "en",
        "datePublished": catalog["release_date"], "version": catalog["release"], "url": canonical,
        "keywords": paper["keywords"], "isAccessibleForFree": True,
        "encoding": {"@type": "MediaObject", "contentUrl": pdf_url, "encodingFormat": "application/pdf"},
    }
    author_names = []
    author_data = []
    for a in paper["authors"]:
        person = {"@type": "Person", "name": a["name"]}
        if a.get("affiliation"):
            person["affiliation"] = {"@type": "Organization", "name": a["affiliation"]}
        if a.get("role"):
            person["jobTitle"] = a["role"]
        author_data.append(person)
        designation = a.get("affiliation") or a.get("role")
        author_names.append(a["name"] + (f" ({designation})" if designation else ""))
    if author_data:
        data["author"] = author_data
    author_line = ", ".join(author_names) or "Author and affiliation pending confirmation"
    if paper["doi"]:
        tags["citation_doi"] = paper["doi"]
        data["identifier"] = "https://doi.org/" + paper["doi"]
        doi_link = f'<a href="{escape(data["identifier"], quote=True)}">Zenodo DOI</a>'
    else:
        doi_link = ""
    disclosure = (
        f'<p>AI-assisted research with ChatGPT and Codex. '
        f'<a href="{catalog["repository"]}/blob/main/AI_DISCLOSURE.md">Research disclosure</a>.</p>'
    )
    theorem_links = "".join(
        f'<li><a href="../../theorems/index.html#{r["anchor"]}">{r["id"]} · {escape(r["title"])}</a></li>'
        for r in records if r["paper"] == pid and r["kind"] == "main"
    )
    main = f"""<article class="article-page">
<p class="eyebrow">Paper {pid[-1]} · {escape(paper['edition'])}</p>
<h1>{escape(title)}</h1>
<p class="translation" lang="zh-Hans">{escape(paper['title_zh'])}</p>
<p class="author-line">{escape(author_line)} · <time datetime="{catalog['release_date']}">{catalog['release_date']}</time></p>
<p class="actions"><a class="primary" href="{pdf}" download>Download PDF</a><a href="../../citations.bib">BibTeX</a><a href="{version_tree(catalog)}/papers/{pid}/{pid}.tex">LaTeX source</a>{doi_link}</p>
{disclosure}
<section aria-labelledby="abstract"><h2 id="abstract">Abstract</h2><p>{escape(abstract)}</p></section>
<section aria-labelledby="main-theorems"><h2 id="main-theorems">Main theorems</h2><ul>{theorem_links}</ul></section>
<p class="keywords">MSC 2020 · {', '.join(paper['msc'])}</p>
<p><a href="{version_tree(catalog)}/papers/{pid}/proof-audit.md">Proof audit</a> · <a href="{version_tree(catalog)}/papers/{pid}/originality-audit.md">Originality audit</a></p>
</article>"""
    return page(catalog, title, paper["summary"], route, "../../", main, tags, data, paper["authors"])


def theorem_page(catalog, records):
    groups = []
    for p in catalog["papers"]:
        pid = p["id"]
        items = []
        for r in records:
            if r["paper"] != pid:
                continue
            proof_links = " · ".join(
                f'<a href="{version_tree(catalog)}/{target(loc)}">Proof source {i}</a>'
                for i, loc in enumerate(r["proof_locations"], 1)
            )
            statement = "\n\n".join(s for s in (r["context_tex"], r["statement_tex"]) if s)
            items.append(f"""<article class="theorem-row" id="{r['anchor']}">
<h3><a href="#{r['anchor']}">{r['id']}</a> · {escape(r['title'])}</h3>
<p class="translation" lang="zh-Hans">{escape(r['title_zh'])}</p>
<p>{escape(r['paper_number'])} · Proof {escape(r['proof_section'])} · Written proof in preprint</p>
<p>{proof_links} · <a href="{version_tree(catalog)}/{r['audit']}">Proof audit</a></p>
<details><summary>Exact statement (LaTeX)</summary><pre>{escape(statement)}</pre></details>
</article>""")
        groups.append(f'<section class="theorem-group"><h2><a href="../papers/{pid}/index.html">{escape(p["title"])}</a></h2>{"".join(items)}</section>')
    content = f"""<section class="intro"><p class="eyebrow">Paper proofs</p><h1>Theorem catalogue</h1>
<p>Ten main theorems and selected supporting results, with stable identifiers and versioned arguments. The catalogue records preprint claims and local audits. Independent validation is not established by this catalogue.</p>
<p class="actions"><a href="../THEOREMS.md" download>Markdown</a><a href="../THEOREMS.tex" download>LaTeX</a><a href="../theorems.json">JSON</a></p></section>
{''.join(groups)}
"""
    return page(catalog, "Theorem catalogue · Schröder Polynomials", DESCRIPTION, "theorems/", "../", content)


def sitemap(catalog):
    xml = Element("urlset", {"xmlns": "http://www.sitemaps.org/schemas/sitemap/0.9"})
    paths = ["", "theorems/"]
    paths.extend(f"papers/{p['id']}/" for p in catalog["papers"])
    for path in paths:
        SubElement(SubElement(xml, "url"), "loc").text = catalog["planned_pages"] + path
    return tostring(xml, encoding="utf-8", xml_declaration=True) + b"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check outputs without writing files")
    args = parser.parse_args()
    catalog = json.loads(read("metadata/papers.json"))
    records = records_for(catalog)
    outputs = {
        "docs/index.html": landing(catalog), "docs/theorems/index.html": theorem_page(catalog, records),
        "docs/sitemap.xml": sitemap(catalog),
    }
    for p in catalog["papers"]:
        outputs[f"docs/papers/{p['id']}/index.html"] = article(catalog, p, records)
    write_or_check(outputs, args.check)
    print(f"{len(outputs)-1} HTML pages and one sitemap.")


if __name__ == "__main__":
    main()
