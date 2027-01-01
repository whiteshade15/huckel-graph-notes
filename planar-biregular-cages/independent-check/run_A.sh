#!/bin/bash
# Methode A : enumeration directe des cartes planaires simples connexes (plantri -pc1m5 -e) + filtre de degres.
P=/tmp/claude-0/pl/plantri
D=/tmp/claude-0/revue-cages
python3 -I - <<'PY' > $D/cas.txt
for m in range(8,14):
    for n in range(12,2*m+3):
        for k in range(1,n+1):
            if k*(m-5)>n-12: break
            if (5*n+k*(m-5))%2: continue
            print(m,n,k,(5*n+k*(m-5))//2)
PY
while read m n k e; do
  # 4 morceaux res/mod en parallele
  for r in 0 1 2 3; do ( $P -pc1m5e$e $n $r/4 2>/dev/null | $D/filtre $m $e 3 > $D/A_tmp_$r.txt ) & done; wait
  tot=$(cat $D/A_tmp_*.txt | awk '/^STAT/{split($4,a,"=");split($5,b,"=");split($6,c,"=");t+=a[2];bad+=b[2];f+=c[2]} END{print "cartes="t" invalides="bad" trouves="f}')
  echo "m=$m n=$n k=$k e=$e $tot"
  grep -h '^G' $D/A_tmp_*.txt | head -1
done < $D/cas.txt
rm -f $D/A_tmp_*.txt
