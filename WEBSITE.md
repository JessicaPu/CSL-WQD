# CSL WQD website

The English website is published at https://jessicapu.github.io/CSL-WQD/.

The site is generated from README.md, docs/CATALOG_eng.md, and
docs/DATA_DICTIONARY_eng.md. Update those Markdown files, then run
python scripts/build_site.py with Python 3.10 or newer. The builder uses
only the Python standard library and supports these documents' Markdown.

For a local preview, run python -m http.server 8765 --directory docs
and open http://localhost:8765/.

GitHub Pages configuration: deploy from the main branch, /docs folder.
Commit the generated HTML files after rebuilding.

Data sources and attribution remain documented in the dataset README.
This website does not assign a new license to third-party data.

README.md is the default English repository overview. README_zh.md
contains the Chinese overview. CSL WQD stands for Collaborative Sensing
Laboratory Water Quality Dataset.
