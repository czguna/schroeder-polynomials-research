# Release audit

December 4, 2026. This report describes the local package prepared for author review.

## Source and mathematics

- All available historical manifests for the numbered freezes and source files from the early stages matched. Paper 1 v1 matched all 13 entries, and Paper 1 v2 matched all 22 entries and reproduced its arithmetic output. No historical file was edited.
- The written proof checks are documented in the [unified proof audit](audits/proof-audit.md). Paper 2 was checked against Müller Theorem 3.3, Jones Theorem 1.2(1), and Guralnick–Zieve Lemma A.2. Paper 3 checks include exceptional fibers, nonreduced intersections, and odd-characteristic edge cases. The [literature audit](audits/originality-and-literature.md) records the public overlaps and two unavailable original full texts.
- No manuscript has undergone external peer review. The audit distinguishes written proofs, finite reproductions, and partial kernel verification.

## Builds and rendering

| File | Pages rendered | Resolved PDF name links | Outline entries | Smallest extracted left/right margins |
| --- | ---: | ---: | ---: | --- |
| Paper 1 | 11 | 50 | 17 | 80.64 pt / 80.63 pt |
| Paper 2 | 8 | 28 | 11 | 79.20 pt / 79.19 pt |
| Paper 3 | 6 | 16 | 13 | 79.20 pt / 79.19 pt |

Tectonic 0.17.0+20260731 built all three manuscripts in independent temporary directories containing their local TeX and bibliography inputs. Logs contain no overfull boxes, undefined references or undefined citations. Paper 2 gives underfull spacing notices in a page and a bibliography line. Their rendered pages remain readable and within margins. The host emitted a Fontconfig diagnostic, but the PDFs rendered normally. Every page was rendered and examined at contact-sheet scale. PyMuPDF 1.27.2.3 checked extracted bounds, bookmarks, and internal link destinations; Pillow 12.2.0 was used for the reviews. External bibliography links are not an offline verification of the linked web services.

## Computation and Lean

- Python 3.12.9 reproduced the Paper 1 and combined Papers 2–3 JSON certificates. The scripts require only Python 3.9 or later and the standard library.
- The eight included Lean files were checked again with Lean 4.19.0 and Mathlib 4.19.0, using the installed dependency cache. [Kernel log](lean/kernel-check.txt) · [Scope](FORMALIZATION.md)
- A clean Mathlib installation from the network was not performed in this audit. A pinned reproduction command is provided. No CI or platform acceptance is claimed.
- The release is designed to verify from the extracted directory. Its file-level and distribution-level integrity checks use SHA-256.

## Publication gate

The manuscripts contain placeholders for human authorship and contact information. The citation record, final AI wording, and licensing decisions remain for the author. This report records the local audit before public upload. The repository and tagged release are identified in the citation record and README. The package includes no third-party article PDFs, caches, credentials, or machine-specific execution paths.
