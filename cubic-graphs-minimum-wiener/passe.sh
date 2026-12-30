#!/bin/bash
# First: gcc -O2 -o /tmp/sa sa.c -lm
# Passage long : 24 graines par ordre, 2e7 iterations. Sortie : journaux/passe_N.log (une ligne par graine)
for n in 40 42 44 46; do
  : > journaux/passe_$n.log
  for s0 in 1 4 7 10 13 16 19 22; do
    for k in 0 1 2; do sd=$((s0+k)); ( echo "graine $sd $(/tmp/sa $n $sd 20000000 1.0 0.12)" >> journaux/passe_$n.log ) & done; wait
  done
done
