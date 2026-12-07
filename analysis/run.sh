#!/bin/sh
# Re-measure the original and refit, from the repo root:  sh analysis/run.sh
set -e
D=analysis/data
python3 analysis/measure.py   $D/original_402.png $D/ridge.npy
python3 analysis/landmarks.py $D/original_402.png $D/ridge.npy $D/landmarks.json
python3 analysis/fit.py   . $D/original_402.png $D/ridge.npy $D/landmarks.json $D/fit.json
python3 analysis/clean.py . $D/original_402.png $D/fit.json $D/clean_leg2.json $D/clean_leg2.png 2
python3 analysis/clean.py . $D/original_402.png $D/fit.json $D/clean_leg3.json $D/clean_leg3.png 3
mkdir -p $D/small && python3 analysis/small.py . $D/clean_leg2.json $D/original_402.png $D/small/sheet
