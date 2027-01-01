/* filtre.c -- lit du planar_code (plantri) sur stdin, verifie chaque graphe
 * (simple, adjacence symetrique, connexe, degre min >= 5, nb d'aretes = E attendu)
 * et retient ceux dont tous les degres sont dans {5,m} avec au moins un sommet de degre m.
 * Usage : plantri ... | ./filtre m E [max_a_imprimer]
 * Sortie : ligne "STAT ..." + les graphes retenus (liste d'aretes, sommets 0-based).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 64
int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: filtre m E [maxprint]\n"); return 2; }
    int m = atoi(argv[1]), E = atoi(argv[2]);
    long maxprint = argc > 3 ? atol(argv[3]) : 5;
    char hdr[15];
    if (fread(hdr, 1, 15, stdin) != 15 || memcmp(hdr, ">>planar_code<<", 15) != 0) {
        fprintf(stderr, "mauvais en-tete\n"); return 2;
    }
    long total = 0, found = 0, bad = 0, printed = 0;
    int mindeg_seen = 1000, maxdeg_seen = 0;
    int adj[MAXN][MAXN], deg[MAXN];
    int c;
    while ((c = getchar()) != EOF) {
        int n = c;
        if (n == 0 || n >= MAXN) { fprintf(stderr, "n non gere %d\n", n); return 2; }
        for (int v = 0; v < n; v++) {
            deg[v] = 0;
            int w;
            while ((w = getchar()) != 0) {
                if (w == EOF) { fprintf(stderr, "EOF inattendu\n"); return 2; }
                if (deg[v] >= MAXN) { fprintf(stderr, "deg trop grand\n"); return 2; }
                adj[v][deg[v]++] = w - 1;
            }
        }
        total++;
        /* verifications : simple, symetrique, connexe, degmin>=5, aretes */
        int ok = 1; long sumdeg = 0;
        static int A[MAXN][MAXN];
        memset(A, 0, sizeof A);
        for (int v = 0; v < n; v++) {
            sumdeg += deg[v];
            if (deg[v] < mindeg_seen) mindeg_seen = deg[v];
            if (deg[v] > maxdeg_seen) maxdeg_seen = deg[v];
            if (deg[v] < 5) ok = 0;
            for (int i = 0; i < deg[v]; i++) {
                int w = adj[v][i];
                if (w < 0 || w >= n || w == v || A[v][w]) ok = 0; else A[v][w] = 1;
            }
        }
        for (int v = 0; v < n; v++) for (int w = 0; w < n; w++) if (A[v][w] != A[w][v]) ok = 0;
        if (sumdeg != 2L * E) ok = 0;
        { int seen[MAXN] = {0}, st[MAXN], sp = 0, cnt = 1; seen[0] = 1; st[sp++] = 0;
          while (sp) { int v = st[--sp]; for (int i = 0; i < deg[v]; i++) { int w = adj[v][i]; if (!seen[w]) { seen[w] = 1; cnt++; st[sp++] = w; } } }
          if (cnt != n) ok = 0; }
        if (!ok) { bad++; continue; }
        int km = 0, good = 1;
        for (int v = 0; v < n; v++) { if (deg[v] == m) km++; else if (deg[v] != 5) { good = 0; break; } }
        if (good && km >= 1) {
            found++;
            if (printed < maxprint) {
                printed++;
                printf("G n=%d k=%d :", n, km);
                for (int v = 0; v < n; v++) for (int i = 0; i < deg[v]; i++) if (v < adj[v][i]) printf(" %d-%d", v, adj[v][i]);
                printf("\n");
            }
        }
    }
    printf("STAT m=%d E=%d cartes=%ld invalides=%ld trouves=%ld degmin_vu=%d degmax_vu=%d\n",
           m, E, total, bad, found, mindeg_seen, maxdeg_seen);
    return 0;
}
