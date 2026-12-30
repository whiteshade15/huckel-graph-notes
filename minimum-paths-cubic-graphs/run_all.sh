#!/bin/bash
# Repeats every computation (about 30 min). Needs: pip install passagemath-nauty networkx
set -e
cd "$(dirname "$0")"; B=$(python3 -c "import sage_wheels;print(list(sage_wheels.__path__)[0]+'/bin')"); W=$(mktemp -d)
g++ -O3 -o $W/ch paths.cpp; g++ -O3 -o $W/mu multi.cpp; g++ -O3 -o $W/mu18 multi18.cpp
for m in 5 7 9 11 13 15 17;do $B/geng -q -C -d2 -D3 $m $(((3*m-1)/2)):$(((3*m-1)/2)) | $W/ch root;done > blocks.txt &
(for n in 4 6 8 10 12 14;do $B/geng -q -c -D3 $n | $B/multig -q -r3 -T | $W/mu;done
for n in 16 18;do $B/geng -q -c -D3 $n | $B/multig -q -r3 -T | $W/mu18;done) > multi.txt &
for n in 4 6 8 10 12 14 16 18 20;do $B/geng -q -c -d3 -D3 $n $((3*n/2)):$((3*n/2)) | $W/ch min;done > min.txt &
$B/geng -q -C -d2 -D3 7 10:10 | while read g;do echo $g | $W/ch root;done > blocks7.txt
wait; (python3 check.py; python3 check_graphs.py | tail -1) | tee check.txt
