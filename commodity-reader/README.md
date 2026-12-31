# Commodity research reader

Independent mobile reader under `commodity-reader/`. Existing macro dashboard files are not changed. 45 catalog entries from the previously assembled X reading list (including explicitly marked author/series supplements and candidates). 14 Chinese editions previously verified; one verified public-domain English PDF is now archived; no licensed Chinese binary has yet been archived. 

## Files
- index.html, reader.css, reader.js: browser book shelf, canvas PDF.js reader (pinned CDN dependency), page navigation, zoom, full-screen, bookmarks, notes and local reading records.
- catalog.json: book metadata and original publisher/legal reading links.
- assets/manifest.json: actual archived files only. Contains the verified 1923 English edition; records source, license, pages, bytes, and SHA-256.
- sync_resources.py: downloads the authorized/public-domain 1923 English edition of Reminiscences of a Stock Operator from Wikimedia Commons; validates PDF header, byte count, exact page count and SHA-256. Requires curl and pdfinfo. Run from repo root: python3 commodity-reader/sync_resources.py.

Trafigura explicitly restricts reproduction without written permission: https://www.trafigura.com/media/taglwndt/2018_trafigura_commodities_demystified_guide_second_edition_english.pdf . Its Chinese/English PDFs are direct original-source reading links, not mirrored. Morgan Downey's free online books likewise are not automatically redistributable. Commercial translations and modern editions require separate authorization. Public-domain English scan is not a Chinese edition. Third-party PDFs may reject browser cross-origin fetching; fallback is a native embedded reader or original-source browser tab. No login circumvention.

Pages deployment depends on repository Pages configuration. No existing Pages configuration or old dashboard files are modified. Do not report a live deployment until HTTP verification succeeds.

## Verified archive
- assets/reminiscences-of-a-stock-operator-1923-en.pdf: 328 pages, 16666837 bytes, SHA-256 `6c650c031b8675d278496fe861547aceb781e7d5b6b058928efa7bfda0149e9f`. GitHub Actions completed successfully (run 53002874071). The catalog and reader prioritize the real repository asset; no other book is represented as locally archived.
- Existing macro dashboard publication remains unchanged. GitHub Pages public endpoint was not independently verified; use a separately scoped deployment for this folder or the linked ChatGPT Page reader.
