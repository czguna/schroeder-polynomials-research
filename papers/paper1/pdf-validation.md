# PDF validation

The distributed 11-page PDF was built with Tectonic 0.17.0. The final TeX log contains no undefined citations, unresolved references or overfull boxes. The bibliography and all nine section headings appear in the PDF.

All pages were rendered for visual inspection. A PyMuPDF pass also checked extracted word boxes and internal link destinations page by page. The minimum measured left and right margins of the extracted words were 80.64 pt and 80.63 pt, respectively. The check included the four main theorems (1.1–1.4), the five elimination results (4.1–4.5), and the recovery and parametric results (5.1–5.2). The author and contact placeholders remain visible.

These checks address the integrity and presentation of the PDF. The mathematical scope of the review is recorded in [proof-audit.md](proof-audit.md).
