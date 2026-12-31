#!/bin/bash
# Reproduit toute la partie calculée de la preuve, en une commande :
#   CADICAL=/chemin/cadical DRATTRIM=/chemin/drat-trim bash reproduire.sh
# Solveurs testés : CaDiCaL commit 601d873c, drat-trim commit 2e3b2dc0 (github.com/arminbiere/cadical, github.com/marijnheule/drat-trim).
# Python : python-sat 1.9.dev28 (seqcounter), sympy. Aucune graine : tout est déterministe.
set -u
CADICAL=${CADICAL:-cadical}; DRATTRIM=${DRATTRIM:-drat-trim}
D=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); cd "$W"
echo "== 1. Seuils (majorisation) =="; python3 "$D/seuils.py"
echo "== 2. Valeurs de E pour quelques polyèdres =="; python3 "$D/verifie.py"
verif () { # $1 = cnf ; imprime le verdict du solveur et de drat-trim
  "$CADICAL" -n --binary=false "$1" "$W/p.drat" > "$W/out.txt" 2>&1
  s=$(grep '^s ' "$W/out.txt"); v=$("$DRATTRIM" "$1" "$W/p.drat" 2>&1 | tr '\r' '\n' | grep '^s ')
  echo "$(basename "$1" .cnf) : $s / drat-trim : $v"; rm -f "$W/p.drat"; }
echo "== 3. k = 12, angle hors 90° et 180° : pas de graphe sans K_{2,3} à 12 sommets et 31 arêtes =="
python3 "$D/cnf_k23.py" 12 31 "$W/k23_12_31.cnf" deg6 > /dev/null; verif "$W/k23_12_31.cnf"
echo "== 4. Angle droit : graphe des droites sans C4, d droites doublées, poids >= B =="
for kb in "8 28" "9 33" "10 35" "11 28" "12 31"; do
  set -- $kb; k=$1; B=$2
  for d in $(seq 0 $((k/2))); do
    l=$((k-d)); tot=$(( l*(l-1)/2 + 3*d*(d-1)/2 + d*(l-d) ))  # poids total si toutes les arêtes sont présentes
    if [ "$tot" -lt "$B" ]; then echo "droit_${k}_${d} : poids total $tot < $B, impossible sans calcul"; continue; fi
    python3 "$D/cnf_droit.py" $l $d $B "$W/droit_${k}_${d}.cnf"; verif "$W/droit_${k}_${d}.cnf"
  done
done
echo "== 5. Contrôles positifs (doivent être SATISFIABLE : maxima exacts de independent-check/geng_droit.txt, avec l = k - d) =="
python3 "$D/cnf_k23.py" 12 30 "$W/c1.cnf" > /dev/null; echo "K23, 12 sommets, 30 arêtes : $("$CADICAL" -n "$W/c1.cnf" | grep '^s ')"
for c in "6 6 28" "8 4 28" "9 3 27" "10 1 22" "12 0 21"; do set -- $c; python3 "$D/cnf_droit.py" $1 $2 $3 "$W/c2.cnf"
  echo "angle droit, l=$1 d=$2 poids >= $3 : $("$CADICAL" -n "$W/c2.cnf" | grep '^s ')"; done
cd /; rm -rf "$W"
