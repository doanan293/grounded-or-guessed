# make vi | paper | tmlr | all | check | arxiv | clean   (one final report: vi/main.pdf; the paper: paper-en/main.pdf)
.PHONY: all vi paper tmlr check arxiv clean
all: vi paper
vi:
	cd vi && latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
paper:
	cd paper-en && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
tmlr:
	python3 tmlr/make_sections.py
	cd tmlr && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
# build both, fail on undefined citations/references or hand-typed numbers in the text (not the preamble)
check: vi paper
	! grep -E "(Citation|Reference) .* undefined" vi/main.log paper-en/main.log
	cd ../Code && .venv/bin/python scripts/lint_numbers.py ../Paper/vi/chapters ../Paper/vi/frontmatter ../Paper/paper-en/sections
arxiv: paper
	./make_arxiv.sh
clean:
	cd vi && latexmk -C main.tex; cd paper-en && latexmk -C main.tex
