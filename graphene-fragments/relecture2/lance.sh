#!/bin/bash
# N de 29 a 60, defaut maximal D=floor(p^2/6)-N <= 6, 200 s par valeur
one(){ n=$1; p=0; while [ $((p*p)) -lt $((6*n)) ] || [ $(((p+n)%2)) -ne 0 ]; do p=$((p+1)); done; d=$((p*p/6-n)); [ $d -le 6 ] && { timeout 200 ./enum_iso $n 1 || echo "$n delai D=$d"; }; }
export -f one; seq 29 60 | xargs -P 2 -I{} bash -c 'one {}' > enum-suite.txt
