#!/bin/bash
# lance.sh : refait toute la table (n = 4..26) sur 4 coeurs, puis le test d'unicite a alpha_n + 0.01.
# Usage : bash lance.sh [nmax]   (26 par defaut ; environ 12 minutes ; sortie attendue : journaux/table.txt)
cd "$(dirname "$0")"; mkdir -p /tmp/tri journaux; gcc -O2 -o /tmp/tri/alpha alpha.c -lm || exit 1
nmax=${1:-26}; : > journaux/table.txt
for n in $(seq 4 $nmax); do
  for p in 0 1 2 3; do /tmp/tri/alpha $n $p 4 > /tmp/tri/o_$p.txt & done; wait
  cat /tmp/tri/o_?.txt > journaux/alpha_$n.txt
  al=$(grep -h -o 'alpha=[0-9.]*' /tmp/tri/o_?.txt | cut -d= -f2 | sort -g | head -1)
  tot=$(grep -h -o 'arbres=[0-9]*' /tmp/tri/o_?.txt | cut -d= -f2 | paste -sd+ | bc)
  th=$(echo "$al + 0.01" | bc -l)
  for p in 0 1 2 3; do /tmp/tri/alpha $n $p 4 $th > /tmp/tri/u_$p.txt & done; wait
  nb=$(grep -h -o 'sous_le_seuil=[0-9]*' /tmp/tri/u_?.txt | cut -d= -f2 | paste -sd+ | bc)
  echo "n=$n arbres=$tot alpha_n=$al arbres_avec_alpha(T)<alpha_n+0.01:$nb" | tee -a journaux/table.txt
done
