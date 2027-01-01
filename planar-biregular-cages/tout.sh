#!/bin/sh
# Relance complète : pour m = 8..13 et n = 12..2m+2, existe-t-il un graphe planaire de degrés {5,m} ?
P=${1:-/tmp/claude-0/pl/plantri}
for m in 8 9 10 11 12 13; do
  n=12; while [ $n -le $((2*m+2)) ]; do
    python3 cages_plantri.py $P $m $n | head -2
    n=$((n+1))
  done
done
