# Resume

Edit `resume.tex` and run these commands from the project directory.

| Command | Result |
| --- | --- |
| `make` | Build `resume.pdf` with pdfLaTeX. |
| `make text` | Build as needed and print the PDF’s extracted text for review. |
| `make check` | Build as needed and verify that the PDF has one page and extractable text. |

You need Make, pdfLaTeX, and Poppler (`pdfinfo` and `pdftotext`). The Makefile uses `pdflatex` on `PATH` first, then checks `~/.TinyTeX/bin`. Set `PDFLATEX=/path/to/pdflatex` when running `make` to override the compiler.

For a minimal TeX Live or TinyTeX installation, install the document packages with `tlmgr install lm preprint titlesec xcolor enumitem hyperref babel-english fontawesome5`. Build logs and intermediate files are stored in `.build/`.
