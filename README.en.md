[简体中文](README.md)　|　**English**

# Black-and-white PDF template

`typeset-study-notes` is a reusable PDF template for assistants that support Agent Skills. It applies consistent typography, margins, headings and figures to new PDFs. Your request determines the content and structure of each document.

[View the sample PDF](docs/sample.pdf) · [See the sample source](assets/sample.tex) · [View layout settings](assets/layout.tex)

## One layout, three uses

| Task | Example request | Content handling |
| --- | --- | --- |
| Create a document | Write a two-page event plan and deliver it as a PDF. | Write to the brief and typeset the result. No source document or fixed section structure is required. |
| Transcribe text | Export the previous answer to PDF verbatim. | Preserve every word, punctuation mark, number, formula and line of code. Render the formatting markup. |
| Transcribe images | Turn these photos of the board into a PDF. | Reproduce all legible content as closely as possible, including marginal notes, diagrams and indices. Mark only genuinely unreadable portions. |

For a request such as “Copy each question exactly and add a worked solution,” the questions stay verbatim and the solutions are written to order. Explicit layout choices, including orientation, paper size, color or a supplied template, take priority over the corresponding defaults. Merging, splitting or adding bookmarks preserves the existing pages.

## Default style

- **Pages** use single-column portrait A4 with black text on white. Side margins are 18.5 mm, with 20.7 mm at the top and 18 mm at the bottom. The first page has no running header. Centered page numbers start at 01.
- **Text** uses a serif body at 10.8 pt with 17.8 pt baseline spacing and bold sans-serif headings. Text is searchable, with bookmarks for heading levels.
- **Equations and figures** use math fonts, aligned derivations, fine horizontal table rules and distinguishable line styles, markers and labels.
- **Code** uses a monospaced font. Listings, sample inputs and outputs have separate thin black frames. Indentation, blank lines and quotes are preserved.

## Use with an assistant

Load [SKILL.md](SKILL.md) from the repository root and keep the subdirectories intact. If the assistant supports automatic invocation, ask for a PDF as usual. You can also select the template explicitly.

> Use $typeset-study-notes to make a PDF from this material.

For a local installation, clone the repository into your assistant’s skills directory.

~~~sh
git clone https://github.com/yszhengys/typeset-study-notes.git
~~~

## Build locally

Install Python 3.9+, XeLaTeX, Noto Serif CJK SC, Noto Sans CJK SC, Noto Sans Mono CJK SC, Latin Modern Math and either PyMuPDF or Poppler. Font versions can affect line breaks.

From the repository root, compile the two-page sample or initialize a new document.

~~~sh
python3 scripts/build.py assets/sample.tex -o demo/sample.pdf
python3 scripts/build.py --init work
~~~

Replace the placeholders in `work/main.tex` with your content. Compile only reviewed local sources.

~~~sh
python3 scripts/build.py work/main.tex -o work/document.pdf
~~~

The [build script](scripts/build.py) generates the PDF, page previews, extracted text and a log. The assistant handles writing and image transcription. Check `work/document-review/` for missing glyphs, page breaks and bookmark targets before delivery. Use a new output path and an empty review directory for each rebuild.

For layout overrides, edit the working copy. Use `--page-mm 297 210` to check a landscape A4 document or `--allow-color` to permit explicitly requested text colors. These options affect validation only. The TeX source controls the layout.
