#!/bin/bash
# bash c60_bas.sh : exclut 38 types (et moins) pour le C60. Quelques minutes.
set -e; cd "$(dirname "$0")"; g++ -O3 -march=native -o /tmp/c60_ens relecture/c60_ens.cpp; /tmp/c60_ens 22 > /tmp/ens22.txt
grep '^E' /tmp/ens22.txt | cut -d' ' -f2,3 > relecture/c60_aretes.txt
python3 c60_bas.py; g++ -O3 -march=native -o /tmp/c60_bas c60_bas.cpp
p=(); for i in 0 1 2 3;do /tmp/c60_bas /tmp/ens22.txt 22 $i 4 & p+=($!); done; for x in "${p[@]}";do wait $x;done
