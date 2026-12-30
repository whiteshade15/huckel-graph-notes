# bash lance.sh N   (N <= 16): 4 processes, output in journaux/benz_N_p.txt; then: python3 somme.py N
cd "$(dirname "$0")"; mkdir -p journaux; N=$1
gcc -O2 -o /tmp/benz benz.c || exit 1
for p in 0 1 2 3; do /tmp/benz $N 4 $p > journaux/benz_${N}_$p.txt & done
wait
