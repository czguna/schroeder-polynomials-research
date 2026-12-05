# Discoverability and citation handoff

Prepared locally on 2026-12-05 against the PDFs and TeX of [v1.0.0-preprint](https://github.com/czguna/schroeder-polynomials-research/releases/tag/v1.0.0-preprint). The release identifies the underlying manuscripts. The accompanying metadata and site are an unpublished candidate. See the [final audit](FINAL-RELEASE-AUDIT.md) and the [GitHub and Pages checklist](GITHUB-UPDATE-CHECKLIST.md).

| Use | Entry point |
| --- | --- |
| Human and research-agent discovery | [Research index](RESEARCH_INDEX.md), [agent guide](AGENTS.md), [open problems](OPEN_PROBLEMS.md), [failed approaches](FAILED_APPROACHES.md) |
| Exact statements and proof locators | [Theorems in Markdown](THEOREMS.md), [LaTeX](THEOREMS.tex), [machine index](docs/theorems.json) |
| Citation and deposit | [BibTeX](CITATIONS.bib), [paper metadata](metadata/papers.json), [Zenodo plan](metadata/zenodo/README.md) |
| Static preview | [Home](docs/index.html), [Paper 1](docs/papers/paper1/index.html), [Paper 2](docs/papers/paper2/index.html), [Paper 3](docs/papers/paper3/index.html) |

## Reproduce locally

Run from this repository copy with Python 3.9 or later. Generation and checks use only the standard library.

    python -B tools/build_catalogue.py
    python -B tools/build_pages.py
    python -B tools/verify_discoverability.py

Use the catalogue generation commands after editing the inputs and before freezing a new revision. The generation inputs are **metadata/papers.json**, **metadata/theorem-registry.json**, and the present manuscript TeX and PDFs. The main statements are extracted from their labelled LaTeX theorem environments. Stable IDs retain their meaning independently of future changes in paper numbering. The PDF links and release references remain pinned to this manuscript version. The preview can be opened directly as files or served from **docs/** with **python -m http.server 8000 --directory docs**.

## Pages and scholar metadata

The site uses static HTML, one abstract page per paper, a same-site text PDF for each, and a sitemap for the default GitHub project URL. Navigation uses ordinary relative links. Each paper exposes the title, date, and PDF location in citation meta tags and provides structured article data. Empty author and DOI fields are omitted from these tags. The author and affiliation status is visible on each page.

Google Scholar’s metadata parsing requires a confirmed author name alongside title and year. Supply confirmed author objects with name and optional affiliation in the paper catalogue to refresh the HTML heading, citation tags, structured data, BibTeX and deposit template. If the manuscript front matter changes, issue a new manuscript version and recheck the PDF correspondence. Indexing is determined by the external service. [Google Scholar inclusion guidelines](https://scholar.google.com/intl/en/scholar/inclusion.html)

After explicit approval to publish the site, the suggested source is **main /docs** in GitHub Pages settings. The static files include **.nojekyll**. There is no auto-deploy workflow in this package. Verify the final site URL, canonical links, sitemap and PDF download locations after any authorized deployment. [GitHub Pages publishing sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

**中文说明** 此目录是本地交付版本。预览页可离线打开。三篇 PDF 与既有 GitHub 标签中的版本一致。学术抓取所需的已确认作者字段仍待补充。

## Validation of this candidate

The offline verifier reproduced the catalogue, BibTeX, deposit metadata and five HTML pages. It checked the local navigation and sitemap, term identifiers, source locators, and the three PDF byte matches. All 20 numbered catalogue locators were also checked against the text of the frozen PDFs. The independent LaTeX catalogue compiled to five pages with no undefined references or overfull boxes. The five pages were rendered locally. The homepage and Paper 2 also passed a separate 375-pixel viewport check. No live indexing or remote deposit was performed.
