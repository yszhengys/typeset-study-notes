#!/usr/bin/env python3
"""Initialize or compile a handout and produce page images for review. Python 3.9+."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def run(args, cwd, env=None):
    result = subprocess.run([str(a) for a in args], cwd=cwd, env=env,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            timeout=240, encoding="utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError(f"{args[0]} failed\n{result.stdout[-2600:]}")
    return result.stdout


def init(work):
    work.mkdir(parents=True, exist_ok=True)
    files = ("layout.tex", "main.tex")
    if any((work / filename).exists() for filename in files):
        raise ValueError("Choose a new work directory. A template file already exists.")
    for filename in files:
        with (work / filename).open("xb") as out:
            out.write((ASSETS / filename).read_bytes())
    print(work / "main.tex")


def tex_env(tmp, src):
    """Use normal TeX Live first. Support minimal Debian images with no generated format."""
    env = os.environ.copy()
    dist = Path("/usr/share/texlive/texmf-dist")
    lang = dist / "tex/generic/config/language.us"
    if lang.exists() and shutil.which("kpsewhich") and shutil.which("xetex"):
        query = ["kpsewhich", "-progname=xelatex", "-engine=xetex", "xelatex.fmt"]
        if subprocess.run(query, cwd=tmp, capture_output=True, timeout=20).returncode:
            # Build in the temporary directory only, with no global TeX configuration changes.
            local = tmp / "texmf"
            local.mkdir()
            env.update(TEXMF="{"+str(local)+",/etc/texmf,/usr/share/texmf,"+str(dist)+"}",
                       TEXMFVAR=str(local), TEXMFSYSVAR=str(local),
                       TEXFORMATS=".:"+str(tmp)+":",
                       TEXMFCNF="/etc/texmf/web2c:"+str(dist / "web2c")+":")
            shutil.copyfile(lang, tmp / "language.dat")
            run(["xetex", "-ini", "-etex", "-no-shell-escape", "-progname=xelatex",
                 "-jobname=xelatex", "-interaction=nonstopmode", "-halt-on-error",
                 "xelatex.ini"], tmp, env)
    # Local layout edits take priority over the installed template.
    env["TEXINPUTS"] = os.pathsep.join((".", str(src.parent), str(ASSETS),
                                       env.get("TEXINPUTS", ""), ""))
    return env


def review_pdf(pdf, dest, want_outline, dpi):
    """Export pages and text. Fail on visible clipping, blank pages and broken bookmarks."""
    problems = []
    try:
        import pymupdf as fitz
    except ImportError:
        try:
            import fitz
        except ImportError:
            fitz = None
    if not hasattr(fitz, "open"):
        for exe in ("pdfinfo", "pdftoppm", "pdftotext"):
            if not shutil.which(exe):
                raise RuntimeError("Install PyMuPDF or Poppler for preview generation.")
        info = run(["pdfinfo", pdf], dest, dict(os.environ, LC_ALL="C"))
        if not re.search(r"Page size:.*\(A4\)", info):
            problems.append("Check page size. Expected A4.")
        run(["pdftoppm", "-r", dpi, "-png", pdf, "page"], dest)
        run(["pdftotext", "-layout", pdf, "text.txt"], dest)
        if not (dest / "text.txt").read_text(encoding="utf-8").strip():
            problems.append("PDF contains no selectable text.")
        print("Poppler fallback. Inspect bookmark targets and page margins manually.")
        return problems
    with fitz.open(pdf) as doc:
        toc = doc.get_toc()
        if want_outline and not toc:
            problems.append("Missing PDF outline. Check title commands and compile twice.")
        if any(not 1 <= item[2] <= len(doc) for item in toc):
            problems.append("Invalid bookmark target.")
        text = []
        for num, page in enumerate(doc, 1):
            w, h = page.rect.width, page.rect.height
            if abs(w - 595.28) > 1 or abs(h - 841.89) > 1:
                problems.append(f"Page {num} is not portrait A4.")
            spans = [s for b in page.get_text("dict", flags=0)["blocks"]
                     for line in b.get("lines", []) for s in line["spans"] if s["text"].strip()]
            body = [s for s in spans if 55 < s["origin"][1] < h - 45]
            if not body:
                problems.append(f"Page {num} has no selectable body text.")
            if any(s["bbox"][0] < 44 or s["bbox"][2] > w-44 or
                   s["bbox"][1] < 8 or s["bbox"][3] > h-8 for s in spans):
                problems.append(f"Page {num} has text outside the expected bounds.")
            if any(s["color"] != 0 for s in spans):
                problems.append(f"Page {num} contains colored text.")
            page_text = page.get_text()
            if "\ufffd" in page_text:
                problems.append(f"Page {num} contains a replacement character.")
            text.append(page_text)
            page.get_pixmap(matrix=fitz.Matrix(dpi/72, dpi/72), alpha=False).save(
                str(dest / f"page-{num:03d}.png"))
        (dest / "text.txt").write_text("\f".join(text), encoding="utf-8")
        (dest / "outline.txt").write_text(
            "".join("  "*(level-1)+f"{title}  {page}\n" for level,title,page in toc),
            encoding="utf-8")
        print(f"{len(doc)} pages, {len(toc)} bookmarks")
    return problems


def compile_notes(src, output, review, dpi):
    if not shutil.which("xelatex"):
        raise RuntimeError("XeLaTeX is required. Install a distribution with XeTeX.")
    if src.suffix.lower() != ".tex" or not src.is_file():
        raise ValueError("Provide a typeset .tex source. Use --init DIR to start.")
    if output.suffix.lower() != ".pdf" or output == src:
        raise ValueError("Use a separate .pdf path as output.")
    if output.exists():
        raise ValueError(f"Output already exists. Use a new path: {output}")
    if review.exists() and (not review.is_dir() or any(review.iterdir())):
        raise ValueError(f"Choose an empty review directory: {review}")
    review.mkdir(parents=True, exist_ok=True)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="study-notes-") as folder:
        tmp = Path(folder)
        env = tex_env(tmp, src)
        shutil.copyfile(src, tmp / "document.tex")
        flags = ["xelatex", "-no-shell-escape", "-file-line-error", "-halt-on-error",
                 "-interaction=nonstopmode", "document.tex"]
        try:
            for _ in range(2):
                run(flags, tmp, env)
        finally:
            if (tmp / "document.log").exists():
                shutil.copyfile(tmp / "document.log", review / "build.log")
        log = (review / "build.log").read_text(encoding="utf-8", errors="replace")
        alerts = ("Overfull ", "Missing character:", "Package layout Warning:",
                  "LaTeX Font Warning: Font shape", "LaTeX Warning: There were undefined references")
        issues = [line for line in log.splitlines() if line.startswith(alerts)]
        for line in log.splitlines():
            if line.startswith("PAGEHEIGHT"):
                print(line)
        want_outline = re.search(r"\\(?:chaptertitle|sectiontitle|exampletitle|marknote|pdfbookmark)\b",
                                 src.read_text(encoding="utf-8"))
        pdf = tmp / "document.pdf"
        issues.extend(review_pdf(pdf, review, want_outline, dpi))
        print(f"Review images and extracted text: {review}")
        if issues:
            shutil.copyfile(pdf, review / "draft.pdf")
            raise RuntimeError("Fix these issues and rebuild:\n" + "\n".join(dict.fromkeys(issues)))
        with output.open("xb") as dest, pdf.open("rb") as source:
            shutil.copyfileobj(source, dest)
        print(output)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path, nargs="?", help="Reviewed XeLaTeX source")
    ap.add_argument("--init", type=Path, metavar="DIR", help="Copy the clean starter and layout")
    ap.add_argument("-o", "--output", type=Path, help="Destination PDF, default next to source")
    ap.add_argument("--review", type=Path, help="New folder for page images, log and text")
    ap.add_argument("--dpi", default=144, type=int, choices=range(72, 301), metavar="72..300")
    args = ap.parse_args()
    if args.init:
        if args.source or args.output or args.review:
            ap.error("Use --init DIR separately.")
        init(args.init.resolve())
    else:
        if not args.source:
            ap.error("Specify --init DIR or provide a .tex source.")
        src = args.source.resolve()
        output = (args.output or src.with_suffix(".pdf")).absolute()
        review = (args.review or output.with_name(output.stem+"-review")).absolute()
        compile_notes(src, output, review, args.dpi)


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as err:
        sys.exit(str(err))
