# make vi | paper | paper-anon | all | check | arxiv | clean
#   ../Report/main.pdf the Vietnamese essay report (copied to ../Report/bao-cao.pdf)
#   paper-en/main.pdf  the English paper, TMLR template, named preprint (copied to paper.pdf; course and arXiv)
#   paper-en/main-anon.pdf  the same paper, anonymous (for a TMLR submission on OpenReview)
.PHONY: all vi paper paper-anon check arxiv clean
all: vi paper
vi:
	cd ../Report && latexmk -xelatex -interaction=nonstopmode -halt-on-error main.tex
	cp ../Report/main.pdf ../Report/bao-cao.pdf
paper:
	cd paper-en && latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
	cp paper-en/main.pdf paper.pdf
# (SemLoc v2's own public DOI is not identifying, so the check skips it)
paper-anon:
	cd paper-en && latexmk -pdf -interaction=nonstopmode -halt-on-error -jobname=main-anon \
	  -pdflatex='pdflatex %O "\def\anonbuild{}\input{%S}"' main.tex
	if pdftotext paper-en/main-anon.pdf - | sed 's,zenodo.23119381,,' | grep -i -E "doanan293|zenodo|Hanoi|Doan Van|Huynh|Hoang Trung|Do Xuan|Mai Van|Ta Cong|Nguyen Hoang|Nguyen Duc|Doãn|Hoàng|Đỗ|Tạ Công|Nguyễn"; then \
	  echo "identifying text left in the anonymous build"; exit 1; fi
# build both, fail on undefined citations/references, hand-typed numbers in the text (not the preamble)
# or an Evidence claim whose macro, label, data file or script is missing
check: vi paper
	! grep -E "(Citation|Reference) .* undefined" ../Report/main.log paper-en/main.log
	cd ../Code && .venv/bin/python scripts/lint_numbers.py ../Report/chapters ../Report/frontmatter ../Paper/paper-en/sections
	cd ../Code && .venv/bin/python scripts/check_evidence.py
arxiv: paper
	./make_arxiv.sh
clean:
	(cd ../Report && latexmk -C main.tex); (cd paper-en && latexmk -C main.tex && latexmk -C -jobname=main-anon main.tex)
