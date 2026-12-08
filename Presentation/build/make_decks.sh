#!/usr/bin/env bash
# Build, check and export the decks: make_decks.sh [lan1] [lan2] [lan3] [lan4] [baove]  (default: all five)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"; cd "$ROOT"
PY="${DECK_PYTHON:-/usr/bin/python3}"  # needs python-pptx, which the project .venv does not have
S=.claude/skills/ppt-master/scripts; W=Code/runs/slides/bao-cao-lan-1_20261108
declare -A OUT=([lan1]=slide-lan-1.pptx [lan2]=slide-lan-2.pptx [lan3]=slide-lan-3.pptx [lan4]=slide-lan-4.pptx [baove]=slide-bao-ve.pptx)
for deck in "${@:-lan1 lan2 lan3 lan4 baove}"; do
  for d in $deck; do
    $PY Presentation/build/build_deck.py "$d"
    $PY $S/svg_authoring_view.py $W/authoring-svg-flat --refresh-summary > /dev/null
    $PY $S/svg_quality_checker.py $W --roundtrip --json > "$W/validation/qc_$d.txt" 2>&1 || true
    if grep -q "\[ERROR\] With errors: [1-9]" "$W/validation/qc_$d.txt"; then
      grep "\[ERROR\]" "$W/validation/qc_$d.txt" | head -20; echo "quality gate failed for $d"; exit 1; fi
    out=$($PY $S/svg_to_pptx.py $W --roundtrip 2>&1 | grep -o "[^ ]*runs/slides/[^ ]*\.pptx" | tail -1)
    cp "$out" "Presentation/${OUT[$d]}"
    $PY Presentation/build/strip_credits.py "Presentation/${OUT[$d]}"
    # PDF next to the deck, for reading in an editor (LibreOffice render; PowerPoint is the reference)
    soffice --headless --convert-to pdf --outdir Presentation "Presentation/${OUT[$d]}" > /dev/null 2>&1
    # a page left as the raw template ("Classification", Mars/Venus...) means the build or export went wrong
    if pdftotext "Presentation/${OUT[$d]%.pptx}.pdf" - | grep -q "Classification\|Mars is full of iron"; then
      echo "template placeholder text in ${OUT[$d]%.pptx}.pdf: rebuild"; exit 1; fi
    echo "$d -> Presentation/${OUT[$d]} + ${OUT[$d]%.pptx}.pdf"
  done
done
