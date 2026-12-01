#!/usr/bin/env bash
# Builds report/final_report.pdf from report/final_report.md.
# Usage (from the repository root):  bash report/build_report.sh
# Needs: pandoc and a LaTeX install with xelatex.
set -euo pipefail
cd "$(dirname "$0")"

## Figure 5 (RQ5) is included automatically once its PNG is exported to visuals/ with a name starting "rq5"
RQ5_PNG=$(ls ../visuals/rq5*.png 2>/dev/null | head -n 1 || true)
if [ -n "$RQ5_PNG" ]; then
  FIG5="\\\\includegraphics[width=\\\\linewidth]{$RQ5_PNG}\\\\caption{\\\\textbf{Category-share horizontal bar chart.} Answers to \`\`Does your institution have a ChatGPT policy?'' (Q20), as a share of ChatGPT users in each survey year.}"
else
  FIG5="\\\\textbf{Figure 5 (category-share chart, RQ5): not yet exported to visuals/.}"
  echo "WARNING: no visuals/rq5*.png found, Figure 5 left as a placeholder" >&2
fi

sed "s|RQ5_FIGURE_PLACEHOLDER|$FIG5|" final_report.md | pandoc \
  --from markdown --pdf-engine=xelatex \
  -V geometry:margin=1.8cm -V fontsize=10pt -V mainfont="DejaVu Serif" -V sansfont="DejaVu Sans" \
  -V colorlinks=true -V linkcolor=black -V urlcolor=blue \
  -o final_report.pdf
echo "Built report/final_report.pdf"
