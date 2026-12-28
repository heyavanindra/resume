# LaTeX Résumé Template

A one-page résumé template with four font options and light and dark themes. Edit one LaTeX file, then generate all eight PDFs when your draft is ready. The included résumé is the author's own. Replace the contact details and experience with yours before using it.

## Get started

Install [Go Task](https://taskfile.dev/docs/installation/), [TinyTeX](https://yihui.org/tinytex/) or TeX Live, Python 3, and Poppler. On Ubuntu, Poppler is available as `poppler-utils`. On macOS, run `brew install poppler`. Windows users can follow these steps in WSL.

From the root of your clone, install the template's LaTeX packages into your TeX Live or TinyTeX installation:

```sh
xargs tlmgr install < texlive-packages.txt
task
```

Open `output/resume.pdf` to preview the résumé in Inter. If the compiler is outside your `PATH` and the standard TinyTeX directory, run `PDFLATEX=/path/to/pdflatex task`.

## Make it yours

1. Edit [`src/resume.tex`](src/resume.tex) with your contact details, experience, skills, projects, and education.
2. Add your repository and demo URLs in the project heading arguments. Leave a field empty to keep its label as a placeholder.
3. Run `task` as you edit. Run `task sync` when the draft is ready to update the other font sources and rebuild all light and dark PDFs.

Keep your personalized copy in a private clone if you prefer to keep your contact details private. Generated PDFs and LaTeX logs are ignored by Git.

## Commands

| Command | Result |
| --- | --- |
| `task` | Build the light Inter draft in `output/resume.pdf`. |
| `task dark:inter` | Build the dark Inter draft in `output/dark/resume.pdf`. |
| `task plex`, `task roboto`, `task latin-modern` | Build one of the other light font variants. |
| `task dark:plex`, `task dark:roboto`, `task dark:latin-modern` | Build one of the other dark font variants. |
| `task all` or `task dark` | Build the four light or four dark variants, respectively. |
| `task text` | Print the Inter draft's extracted text. |
| `task check` | Build all eight PDFs and verify that each has one page and extractable text. |
| `task sync` | Update the font variants from the draft, then build and check all eight PDFs. |
| `task clean` | Remove the generated PDFs and build files. |

The dark versions read from their corresponding light sources. Edit [`src/dark/theme.tex`](src/dark/theme.tex) to change the shared dark palette. Build logs and extracted text are in `.build/`.

## Contributing

Run `task sync` before opening a pull request so the font variants are up to date. GitHub Actions checks that the generated sources match the draft and that all eight PDFs build successfully.

## License

The template and build scripts are available under the [MIT license](LICENSE). Fonts are installed separately through TeX Live and carry their own licenses.
