#!/usr/bin/env bash
# Κατεβάζει ή ανανεώνει το POE2_HTC (δεν αντιγράφεται στο repo) και παίρνει φρέσκες τιμές από το poe.ninja.
set -euo pipefail
DIR="${POE2_HTC_DIR:-$HOME/.cache/poe2-htc}"
if [ -d "$DIR/.git" ]; then
  git -C "$DIR" checkout -q -- data   # οι τιμές που γράψαμε εμείς την προηγούμενη φορά
  git -C "$DIR" pull -q --ff-only
else
  mkdir -p "$(dirname "$DIR")"
  git clone -q --depth 1 https://github.com/Dboire9/POE2_HTC.git "$DIR"
fi
cd "$DIR"
STAMP=node_modules/.lock-used
cmp -s package-lock.json "$STAMP" 2>/dev/null || {
  npm install --ignore-scripts --no-audit --no-fund --silent && cp package-lock.json "$STAMP"; }
npm run -s update-prices || echo "ΠΡΟΣΟΧΗ: δεν ανανεώθηκαν οι τιμές, ισχύουν όσες είχε το POE2_HTC"
echo "POE2_HTC: $DIR"
echo "commit: $(git log -1 --format='%h %ad' --date=iso)"
grep '"patch"' data/shipped-patch.json
grep -m2 -E '"(patch|updated)"' data/patches/*/prices.json | tail -2
