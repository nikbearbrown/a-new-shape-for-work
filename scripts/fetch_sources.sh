#!/bin/bash
# Fetch the two public inputs into source/ (each into its own folder), with sizes and sha256 printed for the README.
# Run from the repo root:  bash scripts/fetch_sources.sh
# On the Explorer cluster O*NET 31.0 is already at /projects/aiskunks/onet/31.0/db_31_0_text: copy instead of downloading.
set -euo pipefail
mkdir -p source/onet-31.0 source/anthropic-economic-index/labor-market-impacts

# 1. O*NET 31.0 text database (CC BY 4.0, USDOL/ETA), 13,183,034 bytes,
#    sha256 6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9
if [ ! -f "source/onet-31.0/Task Ratings.txt" ]; then
  if ssh -o BatchMode=yes -o ConnectTimeout=10 explorer true 2>/dev/null; then
    for f in "Task Statements.txt" "Task Ratings.txt" "Tasks to DWAs.txt" "GWAs to IWAs to DWAs.txt" "GWAs to IWAs.txt" \
             "Work Activities.txt" "Occupation Data.txt" "Content Model Reference.txt" "Job Zones.txt" "Emerging Tasks.txt" \
             "Job Titles.txt" "Sample of Reported Titles.txt" "Read Me.txt"; do
      scp -q "explorer:/projects/aiskunks/onet/31.0/db_31_0_text/$f" source/onet-31.0/
    done
  else
    curl -sSL -o /tmp/db_31_0_text.zip https://www.onetcenter.org/dl_files/database/db_31_0_text.zip
    shasum -a 256 /tmp/db_31_0_text.zip
    unzip -q -j /tmp/db_31_0_text.zip 'db_31_0_text/*' -d source/onet-31.0
  fi
fi

fetch_verified() (
  local target="$1" sha="$2" url="$3" tmp
  if [[ -f "$target" ]]; then
    printf '%s  %s\n' "$sha" "$target" | shasum -a 256 -c -
    return
  fi
  tmp=$(mktemp "${target}.tmp.XXXXXX")
  trap 'rm -f -- "$tmp"' EXIT
  curl -fsSL -o "$tmp" "$url"
  printf '%s  %s\n' "$sha" "$tmp" | shasum -a 256 -c -
  mv -- "$tmp" "$target"
)

fetch_verified source/anthropic-economic-index/labor-market-impacts/task_penetration.csv \
  85bee872db1d55d3e9a7f4e89da5ae4a5d59aa8ec875d728fbf4b7d820984616 \
  https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/4e5f69fab13a9c3f7d0dcc31a6f893a9818738f6/labor_market_impacts/task_penetration.csv

fetch_verified source/anthropic-economic-index/onet_task_statements.csv \
  82e4c418dc08475ef1263ad1e8c66ffa3357291370cd35ee1065ecea590597ec \
  https://huggingface.co/datasets/Anthropic/EconomicIndex/resolve/a797372f55ea74cb59c51367046c2a486b211e32/release_2025_03_27/onet_task_statements.csv
