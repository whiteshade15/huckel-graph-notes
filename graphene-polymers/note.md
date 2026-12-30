# Combien de contacts peut former un polymère sur le réseau du graphène ?
Cyrus White (whiteshade15), 30 décembre 2026.
Statuts : [P] prouvé ici, [C] cité et lu, [S] supposé ou lu en résumé, [G] conjecturé.

> **Réserves.** Nous n'affirmons pas que ces résultats sont nouveaux. Le théorème A (chaînes ouvertes) est sans doute un corollaire direct de Harary et Harborth (1976), que nous n'avons pas pu lire. L'article de Ferrone et coauteurs (13/12/2026), qui traite les chaînes ouvertes sur les réseaux carré, cubique et triangulaire, a été lu sauf ses documents supplémentaires : il ne traite ni le nid d'abeilles ni les anneaux. Tout dépend du Fait 0, cité et lu, non redémontré ici. Textes et relectures ont été produits avec l'aide d'une IA ; aucun spécialiste ne les a relus.

## 1. Énoncé
Réseau en nid d'abeilles : chaque site a trois voisins. Une *chaîne* est un chemin auto-évitant à n sites, un *anneau* un cycle auto-évitant à n sites (n pair, n ≥ 6). Un *contact* est une paire de sites occupés, voisins sur le réseau mais non consécutifs dans le polymère. W(n) et P(n) sont les maxima du nombre de contacts. Forme équivalente : W(n) est le maximum de (arêtes du sous-graphe induit) − (n−1) sur les ensembles de n sites ayant un chemin hamiltonien ; P(n), le maximum de (arêtes) − n sur ceux ayant un cycle hamiltonien.

Dualité utilisée partout : site = triangle du réseau triangulaire, hexagone = point du réseau triangulaire, deux sites voisins = deux triangles ayant un côté commun. Le périmètre d'un ensemble fini de triangles est le nombre de côtés qui le séparent du complémentaire. Soit p(N) = 2⌈(N+√(6N))/2⌉ − N : c'est le plus petit entier ≥ √(6N) de même parité que N.

**Fait 0.** Tout ensemble de N triangles a un périmètre ≥ p(N). [C] pour un ensemble connexe par côtés, trous permis : Malen, Roldán, Toalá-Enríquez, « Extremal {p,q}-animals », arXiv:2109.05331, corollaire 1.8 (« P_{3,6}(n) = 2⌈(n+√(6n))/2⌉ − n »), tiré du théorème 1.7 dont la preuve (section 5, trous compris par le lemme 5.5) a été lue dans le PDF. Ils y retrouvent les formules de Harary et Harborth, « Extremal animals », J. Combin. Inform. Syst. Sci. 1 (1976) 1-8. Ce texte de 1976 reste inaccessible (ResearchGate refuse l'accès, pas d'autre copie trouvée) : [S], connu par l'article précédent et par OEIS A067628. Pour plusieurs morceaux : √a+√b ≥ √(a+b), et le périmètre a la parité de N. Conséquences : p(N+2) ≥ p(N), p(N+1) ≥ p(N) − 1.

## 2. Résultats
**Théorème A (chaînes) [P, avec Fait 0].** Pour tout n ≥ 1, W(n) = (n − p(n))/2 + 1.

**Théorème B (anneaux, n = 4h+2) [P, avec Fait 0].** Pour h ≥ 1, soit q le plus petit entier ≥ 1 tel que q(q−1) ≥ 6h. Alors P(4h+2) = 2h + 1 − q, c'est-à-dire 2h + 1 − ⌈(1+√(1+24h))/2⌉.

**Théorème C (anneaux, n = 4h) [P, avec Fait 0].** Pour h ≥ 3, P(4h) = (4h − 3 − p(4h+1))/2 − ε, où ε = 1 si 4h = 6k(k+1) avec k ≥ 2 (n = 36, 72, 120, 180...), et ε = 0 sinon. Il n'y a pas d'anneau à 4 ni à 8 sites (la section 7 donnerait b ≥ p(n+1)+3, soit 10 et 12, alors que b ≤ n).

Lecture : le nombre b de côtés de bord (pour un anneau, les sites sans troisième voisin occupé) vaut environ √(6n) pour une chaîne, √(6n)+1 pour un anneau 4h+2, √(6n)+3 pour un anneau 4h. Un anneau de 4h sites enferme toujours un nombre impair de sites vides, et cela lui coûte à peu près un contact par rapport à ses voisins 4h±2. La même alternance 4h+2 / 4h que dans la règle de Hückel apparaît, mais pour une raison purement géométrique.

n : P(n) = 6:0, 10:1, 12:0, 14:2, 16:1, 18:3, 20:2, 22:5, 24:4, 26:6, 28:5, 30:8, 32:7, 34:9, 36:8, 38:11, 40:10, 42:12, 44:12, 46:14, 48:13, 50:16, 52:15, 54:17, 56:17, 58:19, 60:18.

## 3. Préliminaires sur les anneaux
Soit C un anneau, S ses n triangles, b le périmètre de S. Chaque site a exactement un voisin hors des deux de l'anneau ; il est occupé (contact) ou non (côté de bord). Donc **contacts = (n − b)/2**, et il faut minimiser b.
Soit A l'ensemble des h hexagones intérieurs à C et i le nombre de sites strictement intérieurs à C. Par Euler, n = 4h + 2 − 2i. Donc i est pair si n ≡ 2 (mod 4), impair si n ≡ 0. Ces i sites sont vides, et ne touchent jamais l'extérieur, même par un sommet : leurs trois hexagones sont dans C.
Soit j le nombre de triangles des *poches* extérieures : les triangles hors de S, extérieurs à C, que S sépare de l'infini (au sens des composantes connexes topologiques du complémentaire fermé, contact par un sommet compris). Le périmètre se décompose : b = b₀ + b_I + b_J, avec b₀ le périmètre de la région remplie (N = n+i+j triangles), b_I ≥ p(i) si i > 0, b_J ≥ p(j) ≥ 3 si j > 0.

## 4. Théorème A
*Majoration.* Le nombre d'arêtes du sous-graphe induit est (3n − périmètre)/2 ≤ (3n − p(n))/2 ; on retire n − 1.
*Construction.* Pour n ≤ 5, un morceau de l'hexagone a pour périmètre n+2 = p(n). Ensuite, partir de l'hexagone de côté 1 (6 triangles en cycle, p = 6). Longer ensuite les côtés un par un, dans l'ordre, en posant sur chacun une bande de largeur 1 qui le recouvre. À partir de l'hexagone régulier de côté k (aire 6k²), les six bandes ont 2k−1, 2k+1, 2k+1, 2k+1, 2k+1, 2k+3 triangles, et redonnent l'hexagone de côté k+1. Les aires atteintes sont 6k², 6k²+2k−1, 6k²+4k, 6k²+6k+1, 6k²+8k+2, 6k²+10k+3, de périmètres 6k, ..., 6k+5 : c'est chaque fois la plus grande aire a(P) de périmètre P permise par 6N ≤ P² et la parité. Dans une bande, les triangles successifs ont un côté commun, et la fin d'une bande touche le début de la suivante : on obtient un chemin. Le 1er triangle d'une bande ajoute 1 au périmètre, le 2e aussi, puis alternativement −1, +1. Donc pour a(P) < N ≤ a(P+1) le périmètre vaut P+1 si N ≡ P+1, P+2 si N ≡ P (mod 2), ce qui est p(N) puisque p(N) > P. ∎

## 5. Majoration du théorème B
Il faut montrer b = 2q' ⇒ q'(q'−1) ≥ 6h₁, où h₁ = (n−2)/4.

**Cas 1 : i > 0 ou j > 0.** Si i ≥ 2 (pair), b ≥ b₀ + 4 et b₀² ≥ 6(n+2) = 24h₁ + 24. Avec b₀ = 2x : x² ≥ 6h₁ + 6, q' ≥ x + 2, donc q'(q'−1) > x² > 6h₁. Si i = 0 et j ≥ 1, b ≥ b₀ + 3 avec b₀² ≥ 6(n+1) = 24h₁+18 ; x = b₀/2 ≥ 0, q' ≥ x + 3/2, q'(q'−1) ≥ x² + 2x + 3/4 > 6h₁.

**Cas 2 : i = j = 0.** Alors h = h₁, et A (le graphe induit) est un arbre : connexe, sans triangle (i = 0), sans autre cycle (l'intérieur de C est simplement connexe et tout y est dans A).

*Notations.* Pour un ensemble fini V de points, S(V) est l'ensemble des triangles ayant un sommet dans V, 2q(V) son périmètre. Un point est *intérieur* à S(V) si ses six triangles y sont. Poser W₀ = A et W_{k+1} = points intérieurs à S(W_k) et hors de W_k.

(a) *W_{k+2} ⊂ W_k.* Les triangles de S(W_{k+1}) touchent un point intérieur à S(W_k), donc S(W_{k+1}) ⊂ S(W_k). Un point de W_{k+2} est intérieur à S(W_{k+1}), donc à S(W_k), et n'est pas dans W_{k+1} : il est dans W_k.

(b) *Tous les W_k sont des forêts* (graphes induits sans cycle, triangles compris). Pour W₀ = A, oui. Pour W₁ : une arête entre deux points de W₁ a ses deux triangles dans S(A), donc un point de A de chaque côté. Un cycle de W₁ (triangle compris : W₁ n'a pas trois sommets d'un même triangle, car ce triangle est dans S(A)) séparerait deux points de A, impossible car A est connexe et une arête du réseau ne traverse pas une autre. La suite vient de (a) : un sous-graphe induit d'une forêt est une forêt.

(c) *S(W_k) n'a pas de poche.* Pour k = 0, c'est j = 0. Pour k ≥ 1, une poche contient un triangle hors de S(W_k), dont les sommets ne touchent que des triangles de S(W_k) ou de la même poche. Montrons que c'est impossible. S(W_{k−1}) n'a pas de poche (récurrence), donc tout triangle hors de S(W_{k−1}) est relié à l'infini dans le complémentaire de S(W_k) : la poche est faite de triangles de S(W_{k−1}), et ses points sont intérieurs à S(W_{k−1}). Ils ne sont pas dans W_k (le triangle serait dans S(W_k)), donc ils sont dans W_{k−1}, trois sommets d'un triangle dans une forêt : contradiction.

(d) *Une étape.* Soit V = W_k non vide, h points, e arêtes, M = h − e composantes, 2q le périmètre de S = S(V) ; V' = W_{k+1}, avec h', e', q' = q(V'). Soit ∂ l'ensemble des autres points touchés par S (non intérieurs). Alors
 - |S| = 6h − 2e, et le nombre de côtés internes à S est (3|S| − 2q)/2 = 9h − 3e − q. Parmi eux 6h − e touchent V. Les autres sont e' (entre points de V'), g (entre V' et ∂), g₀ (entre points de ∂) : **e' + g + g₀ = 3h − 2e − q = h + 2M − q.** (1)
 - Euler. Dans un grand disque, prendre le graphe G de tous les points hors de V et de toutes les arêtes entre eux, et le sous-graphe K formé des sommets et côtés des triangles hors de S. K est connexe par (c). Les faces de G autres que celles de K extérieures à S sont les classes de triangles de S reliés par des côtés touchant V : une par composante de V, soit M. K a f ≥ 1 faces du côté de S. En soustrayant les deux formules d'Euler, h' − (e'+g+g₀) + M − f = (composantes de G) − 1 ≥ 0, donc **e' + g + g₀ ≤ h' + M − 1.** (2)
 - De (1) et (2) : **h ≤ h' + q − M − 1 ≤ h' + q − 2.** (3)
 - Si V' n'est pas vide : un triangle de S touche V, donc contient au plus deux points de V'. Il y en a o = 6h' − 4e' qui en contiennent exactement un. Un côté opposé à ce point relie soit V à ∂ (2g triangles, deux par arête V'–∂), soit deux points de V (les o − 2g autres). Comme V a e arêtes, au moins o − 2g − e arêtes de V sont opposées à V' des deux côtés, donc internes à S(V'). Donc 2q' ≤ o − 2(o − 2g − e) = −6h' + 4e' + 4g + 2e ≤ −2h' + 4M − 4 + 2(h − M) par (2), et avec (3) sous la forme h' ≥ h − q + M + 1 : **2q' ≤ 2q − 6.** (4)

(e) *Récurrence descendante :* 6h ≤ q(q−1) pour chaque W_k non vide. La suite s'arrête, car q baisse de 3 au moins. Si V' est vide, h ≤ q − 2 par (3), et q(q−1) − 6(q−2) = (q−3)(q−4) ≥ 0. Sinon q ≥ q'+3 ≥ 6 et, x(x−1) étant croissante pour x ≥ 1, 6h ≤ 6h' + 6(q−2) ≤ (q−3)(q−4) + 6(q−2) = q(q−1). ∎

## 6. Construction du théorème B
Coordonnées du réseau triangulaire : (0,1) est à 60° de (1,0) ; voisins ±(1,0), ±(0,1), ±(1,−1). Directions dans l'ordre d'un virage de 60° à droite : D₀ = (1,0), D₁ = (1,−1), D₂ = (0,−1), D₃ = −D₀, D₄ = −D₁, D₅ = −D₂.
*Spirale* : a₁ = origine, puis des segments s = 1, 2, 3, ... de longueurs L_s = ⌈s/3⌉ (1,1,1,2,2,2,3,3,3,...), avec un virage à droite après chacun. Le dernier point d'un segment est un *coin*.

*Distance entre les bras.* Du bout du segment s−6 au bout du segment s, le déplacement est Σ_{k=1..6} L_{s−6+k} D_{d+k}, où d est la direction de s. Comme L_{t+3} = L_t + 1 et D_{t+3} = −D_t, il vaut −(D_{d+1}+D_{d+2}+D_{d+3}) = −2D_{d+2}. Prendre D_d = (1,0) et la droite de s comme y = 0, bout en (X,0) : le segment s−6 est sur y = −2, a pour bout (X,−2) et deux pas de moins, donc couvre les abscisses X−L_s+2 à X.

*A_h est un arbre.* Pour s ≥ 7, la hauteur y descend sur s−5 et s−4, est constante sur s−3, remonte sur s−2 et s−1. Tous les points antérieurs à s−1 sont donc à hauteur ≤ −2 (parce que L_{s−1} ≥ 2, et pour ceux d'avant s−6 par la récurrence suivante : tous les points antérieurs à s sont à hauteur ≤ 0 par rapport à la droite de s ; vrai pour s ≤ 6 par vérification directe ; appliqué à s−6, cela donne la hauteur ≤ −2). Un point de s, à hauteur 0, n'a donc de voisin antérieur que dans s ou s−1 ; si (X₀,0) est le début de s, l'avant-dernier point de s−1 est en (X₀,−1), non voisin de (X₀+1,0). Chaque point n'est voisin que du précédent. Les segments s ≤ 6 (10 points) se vérifient directement (`verif.py`, `spir2.py`). Le bord de la réunion des h hexagones est donc un anneau à 4h+2 sites sans site intérieur, et son b est le périmètre de S(A_h).

*Périmètre.* a_m (m ≥ 2) ajoute quatre triangles, qui ont 3 côtés communs entre eux et 2 avec les triangles contenant a_{m−1}. Soit c le nombre de leurs côtés opposés à a_m qui bordent déjà la région : la variation est 12 − 2(5+c) = 2 − 2c ≤ 2. Si a_m = (x,0) n'est pas un coin et s ≥ 7, le triangle (x,0),(x,−1),(x+1,−1) est nouveau, et de l'autre côté de son côté opposé se trouve le triangle de sommet (x+1,−2), qui appartient au segment s−6 puisque X−L_s+2 ≤ x+1 ≤ X. Donc c ≥ 1 et la variation est ≤ 0. Pour s ≤ 6, les trois points non-coins (m = 5, 7, 9) se vérifient directement. Partant de 6, le périmètre de A_h est donc ≤ 6 + 2·(nombre de coins a_m avec 2 ≤ m ≤ h).
Les coins sont les a_m avec m = 1 + L₁ + ... + L_s = F(q)+1, q = s+2, où F(q) = ⌊q(q−1)/6⌋, car F(q+1) − F(q) = ⌊(q+1)/3⌋ et F(3) = 1. Le périmètre est donc ≤ 2q, où q est le plus petit entier tel que F(q) ≥ h. La majoration de la section 5 donne l'inégalité inverse, d'où l'égalité. ∎

## 7. Majoration du théorème C
n = 4h, i impair. b ≥ p(n+i+j) + p(i) + [j>0]·p(j). Si i = 1, j = 0 : b ≥ p(n+1) + 3. Si i ≥ 3, j = 0 : b ≥ p(n+1) + 5. Si j ≥ 1 : b ≥ p(n+1) − 1 + 3 + 3 = p(n+1) + 5. Donc P(n) ≤ (n − 3 − p(n+1))/2.
*Cas exceptionnel* n+1 = 6k²+6k+1, P₀ = p(n+1) = 6k+3, soit 6(n+1) = P₀² − 3. Supposons b = P₀ + 3. Alors i = 1, j = 0 et la région remplie R (n+1 triangles, connexe, sans trou) a pour périmètre P₀. Un secteur extérieur de 120° en un point du bord se comblerait par deux triangles sans augmenter le périmètre : aire n+3 > P₀²/6, impossible. Un secteur extérieur de 60° se comblerait par un triangle en diminuant le périmètre, impossible aussi. Tout secteur extérieur vaut donc au moins 180° ; un point pincé en aurait deux, ce qui ne laisse pas de place à R. R est un polygone convexe, d'angles 60°, 120° ou 180°. Le site vide T a ses trois voisins dans l'anneau. Un triangle de R ayant un côté au bord a au plus deux voisins dans R : ce n'est pas T, il est dans l'anneau, il a exactement deux voisins (pas d'angle de 60°), et l'anneau utilise ses deux côtés internes. En un point de bord à 120° ces triangles se touchent ; en un point à 180° ils sont reliés par un triangle médian, qui n'est pas T (sinon son voisin perdrait un côté). Chaque côté du bord appartient à un triangle distinct (pas d'angle de 60°), et la marche ainsi forcée le long du bord ne revient jamais sur ses pas : elle ferme un cycle, qui est l'anneau entier. Il y a six angles de 120°, donc cet anneau a au plus 2P₀ − 6 triangles, et n = (P₀²−3)/6 − 1 ≤ 2P₀ − 6 donne (P₀−3)(P₀−9) ≤ 0, soit k ≤ 1. Pour k ≥ 2, b ≥ P₀ + 5 par parité. ∎

## 8. Construction du théorème C
Partir de A_{h−1} (h ≥ 3), de périmètre 2q, et ajouter un point z voisin d'exactement deux points de A_{h−1}, eux-mêmes voisins. Le bord de la réunion des h hexagones est un anneau à 4h sites entourant un site vide T.
- *Pose extérieure* : z est le voisin commun, côté extérieur, des deux derniers points. Trois triangles s'ajoutent sur un côté droit (+1) et T devient vide (+3) : b = 2q + 4.
- *Pose dans le sillon*, possible si ni a_h ni a_{h+1} n'est un coin (a_{h−1} peut en être un). Prendre a_{h−1} pour origine et la direction de a_{h−1} vers a_h pour (1,0), dans les coordonnées de la section 6 : z = (2,−1). Soit L la longueur du segment portant a_h (a_{h−1} en fait partie ou en est le début). Le coin suivant est en (X,0) avec 3 ≤ X ≤ L, d'où X−L+2 ≤ 2, donc le bras voisin contient (2,−2) et (3,−2). (Premier cas : h = 11, donc ce bras existe.) Les trois triangles ajoutés comblent la rangée du sillon et touchent le bout de la région : −1, puis +3 pour T : b = 2q + 2.
Ici 2q−1 est le plus petit impair dont le carré est ≥ 24h − 23, et P₀ = p(4h+1) le plus petit impair dont le carré est ≥ 24h + 6. Un carré impair vaut 1 ou 9 mod 24.
- Si (2q−1)² ≥ 24h + 25, A_{h−1}, A_h et A_{h+1} ont le même q, la pose dans le sillon est possible, P₀ = 2q−1 et b = P₀ + 3.
- Si (2q−1)² ∈ {24h−23, 24h−15, 24h+1}, P₀ = 2q+1 (car (2q+1)² ≥ 24h − 23 + 8q ≥ 24h + 6 dès que q ≥ 4, vrai puisque h−1 ≥ 2) et la pose extérieure donne b = P₀ + 3.
- Si (2q−1)² = 24h + 9 = (6k+3)², alors 4h = 6k(k+1), P₀ = 2q−1 et la pose extérieure donne b = P₀ + 5. Ici k ≥ 2 : pour h = 3, (2q−1)² = 49 = 24h − 23 relève du cas précédent.
Dans chaque cas la majoration est atteinte. ∎

## 9. Contrôles
- `scripts/verif.py` construit chaque anneau et chaque chaîne et recompte tout en entiers.
- `scripts/enum.cpp` énumère tous les chemins auto-évitants jusqu'à n = 36 (aucun usage des preuves) ; sortie `enum36.txt`, comparée par `verif.py`.
- `scripts/sec6.py` contrôle la règle c = 0 aux coins, 1 ailleurs, et la position du bras voisin, sur 3776 points.
- `scripts/ring.cpp`, `ring2.cpp` : liste de toutes les formes de périmètre minimal et recherche d'un cycle hamiltonien, pour 179 longueurs entre 6 et 440. Accord avec les formules dans les 179 cas.

- Relecture adverse par un agent séparé (`relecture/`), programmes écrits sans ouvrir les nôtres : section 5 testée sur les 5 073 588 arbres induits à h ≤ 13 et environ 13 000 grands arbres ; énumération brute des chaînes à n ≤ 36 et des anneaux à n ≤ 42 ; constructions refaites jusqu'à n ≈ 2400. Aucun désaccord. Il a trouvé une identité fausse et une justification insuffisante en section 6 (corrigées ici, puis relues une seconde fois par le même agent, qui les juge justes).

## 10. Dépendances, fragilité, antériorité
- Tout dépend du Fait 0 (sauf le cas 2 de la section 5, autonome).
- Point le plus fragile : la géométrie de la spirale (section 6) et la section 7. L'inégalité d'Euler (2) a été testée sur 7 438 162 étapes sans échec.
- Ce qui ferait changer d'avis : un anneau dépassant la formule, ou un article donnant déjà B ou C.
- Antériorité : rien trouvé sur OEIS (suites P et W), OpenAlex, Zenodo, web, issues GitHub. Voisins : pursekeeper/claims n° 9 et 10 (compte des ensembles de sites, sans contacts), Lee 2018 et Beaton-Guttmann-Jensen 2020 (énumérations de chaînes avec contacts, vues en résumé seulement, [S]). D'après l'article de 2021 (page 2), Harary et Harborth construisent déjà en 1976 des « animaux en spirale » qui atteignent l'optimum. Or une spirale de triangles se parcourt en chemin : le théorème A en est sans doute un corollaire direct, à ne pas présenter comme nouveau. L'article de 2021 ne contient aucun des mots « Hamiltonian », « self-avoiding », « polymer » (recherche dans le texte complet) ; B et C sont l'apport. Absence de résultat de recherche ne vaut pas preuve de nouveauté.
- Voisin récent, trouvé après coup : Ferrone et coauteurs, Comput. Biol. Med., 13/12/2026, doi 10.1016/j.compbiomed.2026.112144 [C, article lu, documents supplémentaires non lus] donnent le maximum exact de contacts des chaînes ouvertes sur les réseaux carré (théorème 6), cubique (théorème 8) et « hexagonal-cell » (équation 8). Ce dernier relie les centres des hexagones : c'est le réseau triangulaire, de degré 6, pas le nid d'abeilles. L'article ne parle pas de chaînes fermées.
