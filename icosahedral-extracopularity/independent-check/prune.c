#include "gtools.h"
/* reject if two vertices have more than MAXCN common neighbours.
   Only pairs involving vertex n-1 or pairs inside N(n-1) can change, but we check all pairs (simple). */
int cnprune(graph *g, int n, int maxn)
{
    int i,j;
    for (i = 0; i < n; ++i)
        for (j = i+1; j < n; ++j)
            if (POPCOUNT(g[i] & g[j]) > MAXCN) return 1;
    return 0;
}
