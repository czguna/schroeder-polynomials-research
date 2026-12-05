# GitHub update and Pages activation checklist

Local handoff, 2026-12-05. The destination is [czguna/schroeder-polynomials-research](https://github.com/czguna/schroeder-polynomials-research). The existing [v1.0.0-preprint release](https://github.com/czguna/schroeder-polynomials-research/releases/tag/v1.0.0-preprint) stays intact.

## Before any public action

1. Confirm author decisions, rights and the separate authorizations in [USER-CONFIRMATIONS.md](release/USER-CONFIRMATIONS.md). The package's per-paper author metadata is currently empty, and the frozen PDF title pages retain their historical placeholders.
2. In an authorized clean Git clone, verify the remote target and check the default branch and existing Pages configuration. This audit observed the default branch and tag at the commit in [PUBLISHED-BASELINE.json](release/PUBLISHED-BASELINE.json). Check again because the repository can change. Before pushing or merging, treat any branch already configured as a Pages source as a public deployment path.
3. Overlay only the reviewed documentation, search metadata, static site and supporting scripts onto a fresh branch. Review the list in [UPDATE-FILES.txt](release/UPDATE-FILES.txt). The manifest can be copied when the original repository tree matches the audited baseline. If the branch has moved, recheck overlap and recompute the manifest for the actual reviewed tree rather than overwriting unrelated work.

In the candidate checkout run the following from its root before any authorized push.

    python -B tools/verify_discoverability.py
    python -B tools/audit_final_release.py
    python -B computation/tests/verify.py

## Review and update the repository

1. Stage the approved files only. Inspect staged changes and verify that no historical paper path changes. These inspection commands do not contact the remote.

       git diff --cached --name-status
       git diff --cached --exit-code -- papers/
       git diff --cached --check

2. Confirm the three added site PDF mirrors match the hashes in the baseline. Review the author fields and absence of private contact information. Review the site canonical URL and sitemap, as well as any change to the draft status.
3. After authorization, create a normal commit and push the review branch, then review and merge the docs PR as approved. Leave the existing tag, release entry and assets in place. Use an ordinary corrective commit for any later documentation rollback.
4. Verify the old tag still resolves to the recorded commit, and the three old asset names and SHA-256 values still match. The web mirrors use identical bytes. This update does not require a new manuscript release or changing the old one.

## Enable GitHub Pages, only after approval

1. Verify the approved files are on the desired branch, normally **main**, and that **docs/index.html** and **docs/.nojekyll** are present.
2. Open the repository's [Pages settings](https://github.com/czguna/schroeder-polynomials-research/settings/pages). Under **Build and deployment**, choose **Deploy from a branch** as **Source**. Choose **main** and **/docs**, then **Save**. Check the deployment in **Actions** and the live URL shown in settings. [GitHub Pages publishing-source guide](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
3. Open the public homepage in a signed-out browser. Open each article directly and follow its PDF download, LaTeX source and proof audit links. Confirm that the live site and each of its listed endpoints return HTTP 200, that the mirrored PDFs are unchanged and served as PDF, and that the canonical URLs, citation PDF URLs and sitemap use the actual HTTPS host and repository prefix.
4. Confirm the live pages and PDFs are publicly readable without authentication, that live response headers and host-level robots rules allow crawling, and that the sitemap covers the home, three article entries and theorem index. Check any future custom domain against all canonical and citation URLs before exposing it. There is no promise of inclusion in Google Scholar or an AI index. [Google Scholar inclusion guidelines](https://scholar.google.com/intl/en/scholar/inclusion.html)

Local tests cover the static assets and a simulated project prefix. The planned live Pages URL returned 404 during the read-only audit. Production deployment and indexing checks remain pending.
