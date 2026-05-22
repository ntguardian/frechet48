#!/usr/bin/env bash
# render_pages.sh START END [OUTDIR]
# Renders PDF pages START..END from frechet48_original.pdf,
# crops each to a full-height PNG, and writes them to OUTDIR (default: /tmp).
#
# Output files: OUTDIR/page_NN.png  (NN = zero-padded page number)
#
# Usage:
#   bash scripts/render_pages.sh 54 79
#   bash scripts/render_pages.sh 54 79 /tmp/mydir

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
PDF="$REPO_DIR/frechet48_original.pdf"
CROP="$SCRIPT_DIR/crop.py"

START="${1:?Usage: render_pages.sh START END [OUTDIR]}"
END="${2:?Usage: render_pages.sh START END [OUTDIR]}"
OUTDIR="${3:-/tmp}"

TMP_PREFIX="$OUTDIR/raw_page"

pdftoppm -r 200 -f "$START" -l "$END" "$PDF" "$TMP_PREFIX"

for ppm in "$OUTDIR"/raw_page-*.ppm; do
    [[ -f "$ppm" ]] || continue
    base="${ppm##*/raw_page-}"   # e.g. "54.ppm" or "054.ppm"
    num="${base%.ppm}"
    png="$OUTDIR/page_${num}.png"
    python3 "$CROP" frac "$ppm" "$png" 0.0 1.0
    rm "$ppm"
done

echo "Pages $START-$END rendered to $OUTDIR"
