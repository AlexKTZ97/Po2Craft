#!/usr/bin/env bash
# Τρέχει το odds.mts μέσα στο POE2_HTC. Πρώτα χρειάζεται μία φορά το setup.sh.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
cd "${POE2_HTC_DIR:-$HOME/.cache/poe2-htc}"
exec npx --yes tsx "$HERE/odds.mts" "$@"
