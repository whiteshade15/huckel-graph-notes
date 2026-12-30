# Contacts maximaux d'un polymère en anneau sur le réseau cubique
Cyrus White (whiteshade15), 30 décembre 2026.
Statuts : [P] prouvé ici, [C] cité et lu, [S] supposé ou lu en résumé, [G] conjecturé.

> **Réserves.** Nous n'affirmons pas que ce résultat est nouveau. L'article de Ferrone et coauteurs (13/12/2026), qui donne la formule pour les chaînes ouvertes, a été lu sauf ses documents supplémentaires : il ne traite pas les anneaux. La preuve n'en dépend pas. Elle dépend du Fait 1, énoncé lu dans l'article cité, dont la preuve n'a pas été revérifiée ici ; pour n ≤ 300 000 il a été recalculé. Textes et relectures ont été produits avec l'aide d'une IA ; aucun spécialiste ne les a relus.

## 1. Énoncé
Un anneau est un cycle auto-évitant de n sites de Z³ (n pair, n ≥ 4). Un contact est une paire de sites occupés voisins, non consécutifs dans l'anneau. P₃(n) est le nombre maximal de contacts. C'est l'énergie minimale, au signe près, de l'homopolymère cyclique (tout hydrophobe) du modèle HP. Forme équivalente : maximum de (arêtes induites) − n sur les ensembles de n sites ayant un cycle hamiltonien.

Pour m ≥ 1, h(m) = ⌈2√m⌉ ; h(0) = 0. Pour n ≥ 1, soit B le plus grand volume ≤ n parmi a³, a²(a+1), a(a+1)² (a ≥ 1), β la demi-surface de cette boîte, r = n − B, et **σ(n) = β + h(r)**.

## 2. État de l'art
- **Fait 1 [C].** Tout ensemble de n sites induit au plus 3n − σ(n) arêtes, et c'est atteint : Agnarsson et Lauria, « Extremal subgraphs of the d-dimensional grid graph », arXiv:1302.6517, théorème 6.4 (E_d(n) = dn − δ_d(n) ; pour d = 3, δ₃ est la somme de la demi-surface du quasi-cube, du demi-périmètre du quasi-carré et de 1 pour la barre, soit σ(n)). Énoncé, définitions et structure de la preuve lus ; preuve non revérifiée. Accord avec OEIS A007818 pour n ≤ 500.
- Alonso et Cerf, « The three dimensional polyominoes of minimal area », EJC 3 (1996) R27 : même décomposition [S, résumé seulement, texte inaccessible d'ici].
- **Chaînes ouvertes : déjà fait.** Ferrone et coauteurs, « Exact geometric bounds on hydrophobic contacts in lattice protein folding », Comput. Biol. Med., 13/12/2026, doi 10.1016/j.compbiomed.2026.112144 [C, article lu, documents supplémentaires non lus] : théorème 8, le maximum pour une chaîne de n sites est 2n + 1 − A_min(n)/2 sur Z³ ; théorème 6, n + 1 − ⌈2√n⌉ sur Z². L'article ne parle pas de chaînes fermées.
- Rien trouvé sur les anneaux (OpenAlex, Zenodo, web, issues GitHub ; recherche refaite le 30/12/2026 au soir).

## 3. Théorème [P, avec Fait 1]
Pour tout n pair ≥ 4, **P₃(n) = 2n − σ(n) − ε(n)**, où ε(n) = 1 si n = a³ + 1 avec a impair ≥ 3 (n = 28, 126, 344, 730...), et 0 sinon.
Fermer la chaîne coûte donc exactement un contact (la liaison de fermeture), sauf quand n vaut un cube impair plus un, où cela en coûte deux [comparaison avec les chaînes : C, théorème 8 de Ferrone et coauteurs].

n : P₃(n) = 4:0, 6:1, 8:4, 10:5, 12:8, 14:9, 16:12, 18:15, 20:16, 22:19, 24:22, 26:25, 28:26, 30:29, 32:32, 34:35, 36:39, 38:40, 40:43, 42:46, 44:49, 46:52, 48:56, 50:57, 52:60, 54:63, 56:66, 58:69, 60:73, 62:76, 64:80.

La majoration P₃(n) ≤ 2n − σ(n) est le Fait 1 moins les n arêtes de l'anneau.

## 4. Constructions
**Outils.** *Pose d'un domino* : si uv est une arête de l'anneau et u', v' deux sites libres, translatés de u et v d'un même vecteur unité, remplacer uv par u u' v' v. *Doigts* : soit C un cycle hamiltonien d'un ensemble Q de cases (x,z), M₁ et M₂ ses deux couplages alternés, et d une profondeur constante sur chaque arête de M₁. Remplacer chaque arête uv de M₁ par l'aller-retour u₀u₁...u_{d−1}v_{d−1}...v₀ dans la direction y donne un anneau occupant {(x,y,z) : (x,z) ∈ Q, 0 ≤ y < d(x,z)}. Il contient toutes les arêtes de direction y de cet ensemble, et les arêtes de M₂ dans le plan y = 0.

**Rectangles.** Un rectangle A × c (A, c ≥ 2, Ac pair) a un cycle hamiltonien contenant la ligne du haut entière : dents horizontales si c est pair (la ligne du bas y est alors aussi entière), dents verticales pendues à la ligne du haut si c est impair.

**Lemme (couche paire).** Soit un anneau remplissant la boîte A × b × c par doigts de profondeur b sur un tel cycle, avec M₂ contenant les paires (0,1), (2,3), ... de la ligne du haut. Soit m pair, 2 ≤ m ≤ Ab. On peut poser au-dessus une couche de m sites de demi-périmètre h(m) dès que
 (α) il existe w pair ≤ A avec 1 ≤ s − w ≤ b et w(s−w) ≥ m, où s = h(m) ; ou
 (β) A = b est impair et m = b² − q avec q impair, 0 < q < b.
*Preuve.* (α) Poser d'abord les dominos sur les paires (2i,2i+1), i < w/2, à y = 0, puis les prolonger en y, domino sur domino (l'arête extérieure du domino précédent est dans l'anneau). Avec m/2 dominos répartis également sur w/2 paires, la profondeur maximale est ⌈m/w⌉ ≤ s − w ; la couche est en escalier, son demi-périmètre est au plus w + (s−w) = s. (β) Remplir de même les colonnes 0..b−2 sur toute la profondeur b ; sur la dernière colonne, poser vers le haut des dominos de direction y sur les arêtes (b−1,y,c−1)–(b−1,y+1,c−1) de la boîte, y = 0, 2, ..., b−q−2 ; elles sont dans l'anneau, qui contient toutes les arêtes de direction y de la boîte. Demi-périmètre 2b ; or m > b(b−1), donc h(m) = 2b. Les demi-périmètres sont minimaux, donc égaux à h(m). ∎

**4.1 B pair, a ≥ 2.** Prendre comme sens vertical c et comme largeur A :
 a pair : a³ → (A,b,c) = (a,a,a) ; a²(a+1) → (a,a+1,a) ; a(a+1)² → (a+1,a+1,a).
 a impair : a²(a+1) → (a+1,a,a) ; a(a+1)² → (a+1,a+1,a).
Dans chaque cas Ac est pair et 0 ≤ r < Ab, r pair. Vérifions (α) ou (β). Si s = 2t+1, on a r ≤ t(t+1), et w est celui de t, t+1 qui est pair. Si s = 2t avec t pair, w = t. Si s = 2t avec t impair, r est pair et ≤ t², donc ≤ t² − 1 = (t+1)(t−1) : w = t+1. (t = 1 donnerait r = 1, exclu.) Il reste à voir que w ≤ A et s − w ≤ b. Comme r < Ab, où {A,b} est {e,e} ou {e,e+1} : s ≤ 2e dans le premier cas, s ≤ 2e+1 dans le second.
 - (A,b) = (a,a), a pair : s = 2t+1 donne t ≤ a−1 ; s = 2t, t pair ≤ a ; s = 2t, t impair ≤ a−1. Tout convient.
 - (a,a+1), a pair : s = 2a+1 donne w = a, s−w = a+1 ; sinon comme ci-dessus.
 - (a+1,a), a impair : s = 2a+1 donne w = a+1, s−w = a ; s = 2a donne w = a+1, s−w = a−1 ; sinon t ≤ a−1.
 - (a+1,a+1), a impair : a+1 est pair, premier cas.
 - (a+1,a+1), a pair, b = a+1 impair : s ≤ 2b−1 convient comme ci-dessus (s = 2b−1 : w = a, s−w = b). s = 2b signifie r > b(b−1) ; r pair < b² impair, donc r = b²−q, q impair < b : cas (β).
Pour a = 1 les boîtes ont une dimension 1 : n = 4 et 6 sont les cycles plans 2×2 et 2×3, qui atteignent 2n − σ(n) = 0 et 1. ✓

**4.2 B = a³, a impair ≥ 3 ; alors r est impair, 1 ≤ r ≤ a² − 2.**
 *(i) r n'est pas un carré.* Alors h(r+1) = h(r), car h n'augmente qu'après un carré t² ou un produit t(t+1), qui est pair. Partir de la boîte a × a × (a−1), de volume pair. Poser dessous une couche de a² − 1 sites (cas (β), q = 1, sur la ligne du bas, dont les paires (0,1), (2,3), ... sont dans M₂ par parité), et dessus une couche de r+1 sites (r + 1 ≤ a² − 1 pair : (α) ou (β) avec A = b = a, comme en 4.1). Les arêtes utilisées en haut et en bas sont disjointes car a − 1 ≥ 2. Un cube privé d'un coin a la même demi-surface 3a² que le cube. Total : a³ + r sites, demi-surface 3a² + h(r). La couche du dessus peut couvrir le coin manquant sans dommage, puisqu'il est sur la face opposée.
 *(ii) r = t², t impair, 3 ≤ t ≤ a − 2.* Prendre Q = carré a×a plus les t cases u_x = (x,a), 0 ≤ x < t. Il existe un chemin hamiltonien du carré de (0,a−1) à (t−1,a−1) : parcourir par lignes, de haut en bas, le bloc des t−1 premières colonnes (a lignes, nombre impair : on finit en bas à droite) ; puis le bloc restant, de largeur impaire, par lignes de bas en haut sur a−3 lignes (nombre pair : on revient à gauche), puis la ligne a−3 vers la droite, puis les deux dernières lignes en zigzag de droite à gauche (largeur impaire : on finit en haut à gauche). Le fermer par u_{t−1}...u₀. Choisir M₁ contenant l'arête u₀v, v = (0,a−1) ; M₁ contient alors aussi u₁u₂, ..., u_{t−2}u_{t−1}. Profondeur t sur ces (t+1)/2 arêtes, a ailleurs. Il manque les a − t sites (nombre pair) de la colonne de v avec y ≥ t : les poser en dominos de direction y (y = t, t+2, ..., a−2) sur la colonne de (1,a−1), voisin de v sur le cycle autre que u₀, qui a la profondeur a puisque t − 1 ≥ 2. On obtient le cube plein surmonté d'un carré t×t : demi-surface 3a² + 2t.
 *(iii) r = 1.* La construction (i) avec r + 1 = 2 donne a³ + 1 sites et la demi-surface 3a² + 3 = σ(n) + 1.
Il reste à prouver que σ(n) n'est pas atteint dans ce dernier cas.

## 5. Le cas n = a³ + 1 (a ≥ 3)
**Proposition.** Un ensemble connexe de n = a³+1 sites de demi-surface 3a² + 2 contient un site n'ayant qu'un voisin occupé. Il n'a donc pas de cycle hamiltonien.

Soit Z_x, Z_y, Z_z le nombre de faces perpendiculaires à chaque axe, divisé par deux : la demi-surface est leur somme. Comme elle vaut 3a² + 2, l'un des trois est ≤ a² ; disons p = Z_z. Couper en couches horizontales, de tailles n₁, ..., n_L ≥ 1. Chaque verticale occupée fournit au moins deux faces horizontales, donc n_i ≤ p. Une couche de m sites a un demi-périmètre ≥ h(m) (w et w' étant les nombres de rangées et de colonnes occupées, ww' ≥ m et le demi-périmètre est ≥ w + w', même si la couche n'est pas connexe). Donc
 **p + Σ h(n_i) ≤ 3a² + 2, avec n_i ≤ p et Σ n_i = a³ + 1.** (1)

**5.1 p = a².** Posons g(x) = 2√x − 2x/a, strictement concave sur [0,a²], nulle aux bouts. Σ h(n_i) ≥ 2(a³+1)/a + Σ g(n_i), et (1) impose Σ g(n_i) ≤ 2 − 2/a = g(1). Soit q le nombre de couches de taille < a² ; leur somme est ≡ 1 (mod a²), donc q ≥ 1. Montrons q = 1. Si q ≥ 2, partir de ces q tailles, toutes dans [1, a²−1]. Tant que deux d'entre elles sont ≥ 2, les écarter à somme constante jusqu'à ce que l'une vaille 1 ou a² : Σ g diminue strictement (concavité stricte), et une taille a² sort de la liste. À la fin, la liste contient des 1 et au plus une taille y ≥ 2, avec g(y) > 0 ; elle n'est pas vide car la somme reste ≡ 1 (mod a²). Si elle contient un 1, Σ g ≥ g(1) à la fin, avec inégalité stricte au total (soit une diminution stricte a eu lieu, soit la liste de départ avait déjà un 1 et un autre élément de g > 0). Si elle ne contient pas de 1, elle est réduite à y < a² avec y ≡ 1 (mod a²), donc y = 1, contradiction. Ainsi Σ g > g(1), contradiction avec (1). Donc q = 1 : a couches de a² sites et une couche d'un seul site, avec égalité partout dans (1). Pour a² sites, un demi-périmètre 2a force w = w' = a, donc un carré a×a plein. Z_z = a² = nombre de sites d'une couche : toutes les couches pleines se projettent sur le même carré et chaque verticale est d'un seul tenant. Le site isolé n'est donc pas entre deux couches pleines : il est au bout, et n'a qu'un voisin.

**5.2 p ≤ a² − 1 est impossible.** Montrons p + Σ h(n_i) ≥ 3a² + 3, avec n = a³+1.
 - *p ≤ (a−1)².* Σ h(n_i) ≥ Σ 2√n_i ≥ 2n/√p. La fonction p + 2n/√p est décroissante pour p ≤ n^{2/3} ; elle vaut en (a−1)² : (a−1)² + 2(a²+a+1) + 4/(a−1) = 3a² + 3 + 4/(a−1) > 3a² + 2. ✓
 - *p = a² − a − i, 1 ≤ i ≤ a − 2.* Pour x ≤ (a−1)², h(x)/x ≥ 2/√x ≥ 2/(a−1). Pour (a−1)² < x ≤ p, h(x) = 2a−1 et h(x)/x ≥ (2a−1)/p. Si (2a−1)/p ≥ 2/(a−1) : somme ≥ p + 2n/(a−1) = 3a² + a + 2 − i + 4/(a−1) > 3a² + 2. Sinon : somme ≥ p + n(2a−1)/p, et n(2a−1)/(a²−a) = 2a² + a + 1 + (3a−1)/(a²−a), donc n(2a−1)/p > (2a²+a+1)(1 + i/(a²−a)) > 2a² + a + 1 + 2i ; total > 3a² + 1 + i ≥ 3a² + 2. ✓
 - *p = a² − a.* Poser g(x) = h(x) − (2a−1)x/p. On a Σ h = 2a²+a+1 + (3a−1)/(a²−a) + Σ g, donc il suffit de Σ g > 1 − (3a−1)/(a²−a). g ≥ 0, et sur chaque palier de h, g est minimale au bout droit (x = m² ou m(m+1)). S'il y a une couche x ≤ (a−1)² : g(m²) = 2m − (2a−1)m²/p et g(m(m+1)) = 2m+1 − (2a−1)m(m+1)/p sont concaves en m, donc minimales aux bouts : 2 − (2a−1)/p, (a−1)/a, 3 − 2(2a−1)/p, 2(a−1)/a ; toutes dépassent 1 − (3a−1)/(a²−a). Sinon toutes les couches sont dans ((a−1)², p] et g = (2a−1)(p−x)/p. Comme n = (a+1)p + (a+1) et p > a + 1, il y a au moins a+2 couches, donc Σ(p−n_i) ≥ p − (a+1) = a²−2a−1 et Σ g ≥ (2a−1)(a²−2a−1)/(a²−a) ≥ 5/3. ✓
 - *p = a² − j, 2 ≤ j ≤ a − 1.* h(x)/x ≥ min(2a/p, (2a−1)/(a²−a)) : pour x ≤ (a−1)², h(x)/x ≥ 2/(a−1) = 2a/(a²−a) ; pour (a−1)² < x ≤ a²−a, h(x) = 2a−1 ; au-delà h(x) = 2a. Dans le premier cas, somme ≥ p + 2an/p > a² − j + 2a² + 2j = 3a² + j ≥ 3a² + 2. Dans le second, somme > a² − j + 2a² + a + 1 ≥ 3a² + 2. ✓
 - *p = a² − 1.* g(x) = h(x) − 2ax/p, qui est ≥ 0 sur [1,p] (par le calcul des bouts de paliers ci-dessous, et g = 2a(p−x)/p au-delà de a²−a). Σ h = 2an/p + Σ g et 2an/p = 2a² + 2 + 2/(a−1) ; il suffit de Σ g > 1 − 2/(a−1). S'il y a une couche x ≤ a² − a : aux bouts des paliers, g(m²) et g(m(m+1)), concaves en m ≤ a−1, sont minimales aux bouts : 2 − 2a/p, 2(a−1)/(a+1), 3 − 4a/p, (a−1)/(a+1) = 1 − 2/(a+1). Toutes dépassent 1 − 2/(a−1). Sinon g = 2a(p−x)/p, il y a au moins a+1 couches (n > ap), Σ(p−n_i) ≥ (a+1)p − n = (a−2)(a+1), Σ g ≥ 2a(a−2)/(a−1) ≥ 3. ✓
Ces minorations étant strictes par rapport à 3a² + 2, elles contredisent (1). ∎

`scripts/exception.py` recalcule le minimum exact du membre de gauche de (1) pour p ≤ a² − 1 et a = 3 à 12 : toujours ≥ 3a² + 3.

## 6. Contrôles
`scripts/anneau3d.py N` construit un anneau pour chaque n pair ≤ N, vérifie que c'est un seul cycle auto-évitant et recompte ses contacts. Résultat pour N = 3000 : aucun échec, exceptions 28, 126, 344, 730, 1332, 2198.

Relecture adverse par un agent séparé, programmes écrits sans ouvrir les nôtres (`relecture/`) : aucune erreur, quelques justifications à compléter (faites ici).
 - Énumération brute de tous les anneaux de Z³ pour n ≤ 20 : accord avec le tableau.
 - n = 28 sans la section 5 ni le Fait 1 : parmi les ensembles connexes de demi-surface ≤ 29 il n'y a que le cube 3×3×3 plus un site (3 classes), tous avec un site de degré 1 ; d'où P₃(28) = 26.
 - Fait 1 recalculé sans l'article pour n ≤ 300 000 : le minimum de p + Σ h(n_i), n_i ≤ p, Σ n_i = n, vaut σ(n). C'est l'inégalité de la section 5 appliquée à tout n. **Pour n ≤ 300 000, le théorème ne dépend donc pas de l'article cité** (calcul).
 - Inégalités de 5.2 en rationnels exacts, a = 3 à 60. Constructions refaites pour n ≤ 5000 et de 29 000 à 30 100.

## 7. Dépendances et fragilité
- Le Fait 1 au-delà de n = 300 000 (sinon la majoration tombe ; les constructions et la section 5 restent).
- Point le plus fragile : la section 5.2 (borne sans marge pour a = 3, mais ce cas est confirmé par énumération), et la nouveauté, tant que l'article du 13/12/2026 n'est pas lu en entier.
- Ce qui ferait changer d'avis : une section « anneaux » ou « chaînes cycliques » dans cet article.
