#!/usr/bin/env bash
# Bundle the English paper (TMLR template, named preprint) for arXiv: Paper/arxiv.tar.gz (flat tree, .bbl included), then compile the bundle in a
# scratch copy to prove it builds on its own.   Run `make paper` first (the .bbl comes from that build).
set -euo pipefail
cd "$(dirname "$0")"
OUT=arxiv; rm -rf "$OUT" arxiv.tar.gz; mkdir -p "$OUT/sections" "$OUT/generated"
cp paper-en/main.tex paper-en/tmlr.sty paper-en/tmlr.bst paper-en/fancyhdr.sty paper-en/broader.tex paper-en/main.bbl "$OUT/"
cp paper-en/sections/*.tex "$OUT/sections/"
# every generated table, figure and the number macros the paper reads
for f in $(grep -rhoE '\.\./generated/[A-Za-z0-9_.-]+' paper-en/main.tex paper-en/broader.tex paper-en/sections | sort -u); do
  b=${f#../generated/}; [ -e "generated/$b" ] && cp "generated/$b" "$OUT/generated/" || cp "generated/$b.tex" "$OUT/generated/"
done
sed -i 's|\.\./generated/|generated/|g' "$OUT/main.tex" "$OUT/broader.tex" "$OUT"/sections/*.tex
sed -i 's|\\bibliography{\.\./references}|\\bibliography{main}|' "$OUT/main.tex"   # arXiv uses main.bbl
tmp=$(mktemp -d); cp -r "$OUT"/. "$tmp"
(cd "$tmp" && pdflatex -interaction=nonstopmode -halt-on-error main.tex > /dev/null && pdflatex -interaction=nonstopmode -halt-on-error main.tex > build.log) \
  || { echo "bundle does not compile: see $tmp/main.log"; exit 1; }
! grep -E "(Citation|Reference) .* undefined" "$tmp/main.log"
tar -czf arxiv.tar.gz -C "$OUT" .
echo "arxiv.tar.gz: $(tar -tzf arxiv.tar.gz | wc -l) files, compiles to $(pdfinfo "$tmp/main.pdf" | awk '/Pages/{print $2}') pages"
rm -rf "$tmp" "$OUT"
