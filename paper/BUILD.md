# Build the manuscript

The manuscript uses the AMS article class, A4 paper, one-inch margins, and BibTeX. The two source files are `manuscript.tex` and `references.bib`.

With a local Tectonic installation and a populated TeX resource cache, run from the repository root.

```sh
cd paper
tectonic --untrusted --only-cached manuscript.tex
```

A complete conventional TeX distribution can also build it.

```sh
cd paper
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
bibtex manuscript
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
```

The output is `manuscript.pdf`. The manuscript lists the exact witness and reference data identifiers. Mathematical replay is separate from typesetting.
