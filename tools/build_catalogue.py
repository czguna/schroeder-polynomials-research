"""Generate cross-referenced catalogue and citation files locally."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
MACROS = {"F": r"\mathbb{F}", "Q": r"\mathbb{Q}", "Z": r"\mathbb{Z}", "gdeg": "r",
          "Disc": r"\operatorname{Disc}", "Tr": r"\operatorname{Tr}"}
PROOF_STATUS = ("Written proof in the identified preprint, with local audit. "
                "Independent mathematical validation is not established here. "
                "Full formalization and external peer review are pending.")


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def json_text(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


def locate(path, marker):
    source = read(path)
    if source.count(marker) != 1:
        raise ValueError(f"Missing or ambiguous locator in {path}: {marker}")
    return {"path": path, "line": source[:source.index(marker)].count("\n") + 1}


def target(location):
    return f"{location['path']}#L{location['line']}"


def records_for(catalog):
    papers = {p["id"]: p for p in catalog["papers"]}
    records = []
    for row in json.loads(read("metadata/theorem-registry.json")):
        paper = f"paper{row['id'][1]}"
        base = f"papers/{paper}/"
        proofs = [locate(base + name, marker) for name, marker in row["proof"]]
        if row["label"] is None:
            body, location = row["statement"], proofs[0]
        else:
            label = rf"\label{{{row['label']}}}"
            source = base + row["source"]
            location = locate(source, label)
            tail = read(source).partition(label)[2]
            chunks = re.split(r"\\end\{(?:theorem|proposition|lemma|corollary)\}", tail, maxsplit=1)
            if len(chunks) != 2:
                raise ValueError(f"No matching theorem end for {row['id']}")
            body = re.sub(r"\\(F|Q|Z|gdeg|Disc|Tr)(?![a-zA-Z])",
                          lambda m: MACROS[m.group(1)], chunks[0].strip())
        records.append({
            "id": row["id"], "anchor": row["id"].lower(), "title": row["title"],
            "title_zh": row["title_zh"], "kind": "main" if "-T" in row["id"] else "supporting",
            "paper": paper, "paper_edition": papers[paper]["edition"], "release": catalog["release"],
            "paper_number": row["number"], "proof_section": row["sections"],
            "statement_tex": body, "statement_location": location,
            "context_tex": row.get("context"), "proof_locations": proofs,
            "scope_note": row.get("scope"), "dependencies": row.get("dependencies", []),
            "status": "preprint-written-proof", "audit": base + "proof-audit.md",
            "independent_validation": "not-established-by-this-audit",
            "full_formalization": False, "external_peer_review": False,
        })
    ids = {r["id"] for r in records}
    if len(ids) != len(records) or any(set(r["dependencies"]) - ids for r in records):
        raise ValueError("Duplicate theorem ID or missing theorem dependency.")
    return records


def markdown_math(text):
    return (text.replace(r"\(", "$").replace(r"\)", "$")
            .replace(r"\[", "$$").replace(r"\]", "$$"))


def markdown(catalog, records):
    parts = [
        "# Theorem catalogue · 定理总表",
        f"Manuscript release **{catalog['release']}** ({catalog['release_date']}). "
        "[LaTeX catalogue](THEOREMS.tex) · [Machine-readable index](docs/theorems.json) · "
        "[Notation](AGENTS.md#notation) · [BibTeX](CITATIONS.bib)",
        "The **T** entries are the main numbered theorems. The **S** entries are selected "
        "supporting results. All entries have written proofs and local proof audits. "
        "An entry does not establish independent mathematical verification or general acceptance. "
        "See [FORMALIZATION.md](FORMALIZATION.md) for the Lean components and "
        "[REPRODUCIBILITY.md](REPRODUCIBILITY.md) for finite calculations. The manuscripts "
        "await external peer review. The [quadratic witness conjecture](OPEN_PROBLEMS.md) remains open.",
        r"Write $F_n(X)=\sum_{j=0}^n S_jX^{n-j}$ with $S_0=1$, and "
        r"$r_q(F_n)=\deg\gcd(F_n,X^q-X)$ over $\mathbb{F}_p$ for $q=p^e$. "
        r"Write $G_n$ for the splitting-field group over $\mathbb Q$ and $P(n)$ "
        r"for the least prime with irreducible reduction, or $+\infty$ if none exists.",
        "## Main results at a glance",
        "\n".join(f"- [{r['id']}](#{r['anchor']}) — {r['title']}" for r in records if r["kind"] == "main"),
    ]
    for paper in catalog["papers"]:
        pid = paper["id"]
        links = [f"[PDF](papers/{pid}/{pid}.pdf)"]
        if paper["doi"]:
            links.append(f"[Zenodo version DOI {paper['doi']}](https://doi.org/{paper['doi']})")
        parts.append(f"## {paper['title']}\n\n" + " · ".join(links))
        for r in records:
            if r["paper"] != pid:
                continue
            parts.extend([
                f"### {r['id']}", f"**{r['title']}** · {r['title_zh']}",
                f"**Provenance.** {r['paper_number']} · {r['paper_edition']} · {r['release']}. "
                f"[Statement source]({target(r['statement_location'])})",
            ])
            if r["context_tex"]:
                parts.append(markdown_math(r["context_tex"]))
            parts.append(markdown_math(r["statement_tex"]))
            proof = " · ".join(
                f"[{Path(loc['path']).name}, line {loc['line']}]({target(loc)})"
                for loc in r["proof_locations"]
            )
            parts.append(f"**Proof.** {r['proof_section']} · {proof}\n\n"
                         f"**Audit.** {PROOF_STATUS} [Paper audit]({r['audit']})")
            if r["scope_note"]:
                parts.append(r["scope_note"])
            if r["dependencies"]:
                deps = ", ".join(f"[{t}](#{t.lower()})" for t in r["dependencies"])
                parts.append(f"**Selected dependencies.** {deps}.")
    return "\n\n".join(parts) + "\n"


def version_tree(catalog):
    return catalog["repository"] + "/blob/" + catalog["release"]


def latex(catalog, records):
    preamble = r"""\documentclass[11pt]{article}
\usepackage{amsmath,amssymb}
\usepackage[margin=.9in]{geometry}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{1em}
\title{Theorem Catalogue for the Schr\"oder Polynomial Manuscripts}
\author{}
\date{Manuscript release v1.0.0-preprint, 4 December 2026}
\begin{document}
\maketitle
\(F_n(X)=\sum_{j=0}^{n}S_jX^{n-j}\), with \(S_0=1\).
For \(q=p^e\), \(r_q(F_n)=\deg\gcd(F_n,X^q-X)\) over
\(\mathbb F_p\). Write \(G_n\) for the splitting-field group over
\(\mathbb Q\), and \(P(n)\) for the least prime with irreducible
reduction, or \(+\infty\) if none exists.

The quadratic witness conjecture remains open. The manuscripts
have local proof audits and await external peer review."""
    parts = [preamble]
    for r in records:
        title = r["title"].replace("Schröder", r'Schr\"oder')
        number = r["paper_number"].replace("§", r"\S ")
        head = rf"\section*{{{r['id']} --- {title}}}" + "\n" + rf"\hypertarget{{{r['anchor']}}}{{}}"
        parts.append(head + "\n" + f"{r['paper'].replace('paper', 'Paper ')}, {number}.")
        if r["context_tex"]:
            parts.append(r["context_tex"])
        parts.append(r["statement_tex"])
        links = [rf"\href{{{version_tree(catalog)}/{target(loc)}}}{{proof source {i}}}"
                 for i, loc in enumerate(r["proof_locations"], 1)]
        links.append(rf"\href{{{version_tree(catalog)}/{r['audit']}}}{{proof audit}}")
        if r["scope_note"]:
            parts.append(r["scope_note"])
        if r["dependencies"]:
            deps = [rf"\hyperlink{{{d.lower()}}}{{{d}}}" for d in r["dependencies"]]
            parts.append(r"\noindent\textit{Selected dependencies.} " + ", ".join(deps) + ".")
        parts.append(r"\noindent\textit{Verification.} " + PROOF_STATUS + " " +
                     ", ".join(links) + ".")
    return "\n\n".join(parts) + "\n\\end{document}\n"


def asset_url(catalog, paper):
    return f"{catalog['repository']}/releases/download/{catalog['release']}/{paper['asset']}"


def bibliography(catalog):
    lines = ["% Unconfirmed author and DOI fields are omitted.", ""]
    for paper in catalog["papers"]:
        title = paper["title"].replace("Schröder", r'{Schr\"oder}')
        lines.append(f"@misc{{{paper['citation_key']},")
        if paper["authors"]:
            names = " and ".join(
                f"{a['family_name']}, {a['given_name']}" if "family_name" in a else a["name"]
                for a in paper["authors"]
            )
            lines.append(f"  author = {{{names}}},")
        if paper["doi"]:
            lines.append(f"  doi = {{{paper['doi']}}},")
        lines.extend([
            f"  title = {{{title}}},",
            f"  year = {{{catalog['release_date'][:4]}}},",
            "  month = dec,",
            f"  howpublished = {{Preprint candidate, GitHub release {catalog['release']}}},",
            f"  url = {{{asset_url(catalog, paper)}}},",
            f"  note = {{{paper['edition']}}}",
            "}", "",
        ])
    return "\n".join(lines)


def deposit(catalog, paper):
    pid = paper["id"]
    path = f"papers/{pid}/{pid}.pdf"
    return {
        "template_status": ("verified public version metadata; not an API payload" if paper["doi"]
                            else "local planning metadata; not an API payload"),
        "resource_type_label": "Publication / Preprint",
        "title": paper["title"], "title_zh": paper["title_zh"],
        "description": paper["abstract"], "language": "eng",
        "keywords": paper["keywords"], "msc2020": paper["msc"],
        "version": catalog["release"], "manuscript_edition": paper["edition"],
        "first_public_release_date_for_exact_version": catalog["release_date"],
        "creators": paper["authors"], "license": paper["license"], "doi": paper["doi"],
        "file": {"path": path, "sha256": sha256((ROOT / path).read_bytes()).hexdigest()},
        "same_version_url": asset_url(catalog, paper),
    }


def catalogue_artifacts(catalog, records):
    md = markdown(catalog, records)
    tex = latex(catalog, records)
    bib = bibliography(catalog)
    export = {
        "schema": "schroeder-theorem-index/v2", "release": catalog["release"],
        "path_base": version_tree(catalog) + "/",
        "papers": catalog["papers"], "theorems": records,
    }
    # On Pages the Markdown is served raw; original proof links resolve to the pinned GitHub tree.
    def site_link(match):
        link = match[1]
        if link.startswith(("#", "https://")):
            return match[0]
        if link == "docs/theorems.json":
            return "](theorems.json)"
        if link == "CITATIONS.bib":
            return "](citations.bib)"
        if link == "THEOREMS.tex":
            return match[0]
        if link.split("#", 1)[0] in {"AGENTS.md", "OPEN_PROBLEMS.md"}:
            return "](" + catalog["repository"] + "/blob/main/" + link + ")"
        return "](" + version_tree(catalog) + "/" + link + ")"

    outputs = {
        "THEOREMS.md": md, "THEOREMS.tex": tex, "CITATIONS.bib": bib,
        "docs/THEOREMS.md": re.sub(r"\]\(([^ )]+)\)", site_link, md),
        "docs/THEOREMS.tex": tex, "docs/citations.bib": bib, "docs/theorems.json": json_text(export),
    }
    for p in catalog["papers"]:
        pid = p["id"]
        outputs[f"docs/papers/{pid}/{pid}.pdf"] = (ROOT / f"papers/{pid}/{pid}.pdf").read_bytes()
        outputs[f"metadata/zenodo/{pid}.json"] = json_text(deposit(catalog, p))
    return outputs


def write_or_check(outputs, check):
    stale = []
    for name, data in sorted(outputs.items()):
        path = ROOT / name
        expected = data.encode("utf-8") if isinstance(data, str) else data
        if check:
            if not path.is_file() or path.read_bytes() != expected:
                stale.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(expected)
    if stale:
        raise SystemExit("Missing or stale generated files: " + ", ".join(stale))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check outputs without writing files")
    args = parser.parse_args()
    catalog = json.loads(read("metadata/papers.json"))
    records = records_for(catalog)
    write_or_check(catalogue_artifacts(catalog, records), args.check)
    print(f"{len(records)} claims, including {sum(r['kind'] == 'main' for r in records)} main theorems.")


if __name__ == "__main__":
    main()
