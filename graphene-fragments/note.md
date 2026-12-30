# Combien de fragments de graphène ont le plus grand nombre de liaisons ?
Cyrus White (whiteshade15), 30 décembre 2026.
Statuts : [P] prouvé ici, [C] cité et lu, [S] supposé ou lu en partie.

> **Réserves.** Nous n'affirmons pas que ce résultat est nouveau. N'ont pas pu être lus : l'article de Harary et Harborth (1976), qui pose la question ; le dépôt Zenodo 25238134 (15/12/2026), dont le sujet est très proche et dont seul le résumé a été lu ; le dépôt Zenodo 25134492, supprimé. Le théorème 1 n'en dépend pas. Le théorème 4 (compte à rotation et réflexion près) repose sur une formule de Macdonald dont l'article de 1972 n'a pas été lu ; sa partie finie est supposée et seulement vérifiée par calcul. Textes et relectures ont été produits avec l'aide d'une IA ; aucun spécialiste ne les a relus.

## 1. Question
On choisit N atomes sur le réseau infini du graphène. Il y a une liaison entre deux atomes choisis voisins. Combien d'ensembles, **à translation près**, ont le plus grand nombre de liaisons ?

Même question autrement : chaque atome est un triangle du réseau triangulaire. Un ensemble X de N triangles a P(X) arêtes de bord et (3N − P(X))/2 liaisons. On compte donc les ensembles de N triangles de périmètre minimal p(N). On note c(N) leur nombre. Deux ensembles qui diffèrent par une rotation ou une réflexion comptent pour deux, sauf s'ils sont translatés l'un de l'autre.

## 2. État de l'art
- [C] p(N) est le plus petit entier ≥ √(6N) de même parité que N (Malen, Roldán, Toalá-Enríquez, arXiv 2109.05331, cor. 1.8 ; aussi Yang et Meyer 2002, résumé lu).
- [C] La même source (section 1) attribue à Harary et Harborth (1976) la question du dénombrement des animaux extrémaux, et dit qu'elle n'est complètement résolue que pour les carrés (Kurz 2008). [S] L'article de 1976 n'a pas été lu.
- [S, résumé seul] Zenodo 25238134 (15/12/2026) : formule pour les hexagones et, au périmètre de sites, pour les carrés. Les triangles n'y sont pas annoncés.
- **Unicité déjà connue.** Que N = 6s² donne un optimum unique est déjà publié : arXiv 2109.05331, th. 6.3 [C] (animaux B, ici les hexagones de 6(k−1)² triangles, k ≥ 2). arXiv 2101.11894, lemme 3.24 [S, relevé par le relecteur], traite aussi les hexagones quasi réguliers. Cet article ne semble pas compter les autres cas (recherche par mots, pas lecture complète).
- Zenodo 25134492 (« Counting polyiamonds with maximum bounding-hexagon perimeter ») : dépôt supprimé par Zenodo le 18/12/2026, non lisible.
- Voisins : Barequet et Ben-Shachar, arXiv 2205.07025 (autres réseaux, périmètre de sites).
- Cherché sans rien trouver sur les triangles : OEIS (trois extraits de la suite), OpenAlex, web, issues et code GitHub, le 30/12/2026. Zenodo n'a été interrogé que par OpenAlex (son interface ne répondait pas). Ce n'est pas une affirmation de nouveauté.

## 3. Résultat
Pour a = (a₀,…,a₅) entiers ≥ 0, a₀+a₁ = a₃+a₄ et a₁+a₂ = a₄+a₅, soit H(a) l'hexagone convexe de côtés a₀,…,a₅ (certains peuvent être nuls). Son périmètre est Σaᵢ et son aire A(a) = (a₀+a₁+a₂)² − a₀² − a₂² − a₄² triangles. On note (q)_m = (1−q)(1−q²)…(1−q^m).

**Théorème 1 [P].** Pour tout N ≥ 1, avec p = p(N),

c(N) = Σ_{a : Σaᵢ = p, A(a) ≥ N} [q^{(A(a)−N)/2}] ∏ᵢ 1/(q)_{aᵢ},

où a parcourt les sextuplets vérifiant les deux égalités de fermeture ci-dessus. (A(a) a la parité de Σaᵢ, donc de N : l'exposant est entier.)

Premières valeurs (N = 1, 2, …) : 2, 3, 6, 14, 36, 1, 6, 27, 110, 3, 24, 135, 2, 27, 198, 3, 42, 356, 6, 87, 774, 14, 210, 1.

**Corollaire 2 [P].** c(N) = 1 si et seulement si N = 6s² : le fragment hexagonal régulier (benzène C₆, coronène C₂₄, C₅₄, C₉₆…) est le seul cas d'optimum unique, à translation près. Le sens « si » était connu (section 2) ; l'apport est la réciproque. À isométrie près, d'autres N ont un optimum unique, par exemple N = 1, 2, 10, 13, 16 : c'est déjà dans arXiv 2109.05331, th. 6.3 et 6.4. L'unicité y est énoncée à isométrie près ; pour N = 6s² elle vaut à translation près, car l'hexagone régulier est invariant.

**Corollaire 3 [P].** limsup log c(N) / N^{1/4} = 2π(2/3)^{1/4} ≈ 5,678.

## 4. Preuve du théorème 1
**Notations.** e₀,…,e₅ : vecteurs unité du réseau à 60° l'un de l'autre, sens direct ; indices modulo 6. e_i + e_{i+2} = e_{i+1}. Deux conséquences de la formule de p(N), avec p = p(N) :
(1) (p−2)²/6 < N ≤ p²/6 ; (2) un ensemble de n triangles, connexe ou non, a un périmètre ≥ √(6n) (la source traite les ensembles connexes ; sinon on somme sur les composantes connexes par arêtes, dont les périmètres s'additionnent : Σ√(6nᵢ) ≥ √(6n)).

**Lemme A (forme).** Si |X| = N et P(X) = p, alors X est connexe par arêtes, sans trou, et son bord est une courbe fermée simple.
*Preuve.* Connexe : il suffit de p(n)+p(m) > p(n+m) pour n, m ≥ 1, puis de regrouper les composantes. Soit N = n+m. Par concavité, p(n)+p(m) ≥ √6(1+√(N−1)), et p(N) < √(6N)+2. La première quantité dépasse la seconde dès que √N − √(N−1) ≤ 1 − 2/√6 = 0,1835…, donc pour N ≥ 8 (√8−√7 = 0,1827…). Pour N = 2,…,7, les minima de p(n)+p(m) sont 6, 7, 8, 9, 10, 9 et p(N) = 4, 5, 6, 7, 6, 7.
Sans trou : remplir un trou de m ≥ 1 triangles donne N+m triangles et un périmètre ≤ p−3 (un trou a au moins 3 arêtes de bord), alors que √(6(N+m)) > √(6N) > p−2.
Simple : si le bord passait deux fois en un sommet z, il y aurait autour de z deux secteurs de X séparés par deux secteurs du complémentaire. Un chemin de X reliant les deux premiers sépare les deux autres, donc l'un serait dans un trou. ∎

**Mots.** On parcourt le bord de X dans le sens direct (X à gauche). Un *mot* de période p est une suite w : ℤ → ℤ avec w(j+p) = w(j)+6 ; la lettre w(j) désigne le pas e_{w(j)}. On identifie deux mots égaux à un décalage de j près. aᵢ est le nombre de lettres ≡ i mod 6 par période. Une *inversion* est une paire j < k avec w(j) > w(k), modulo la période ; inv(w) est leur nombre. Le seul mot de type a sans inversion est le mot croissant ; si le mot se ferme, c'est le bord de H(a).

*Relèvement.* Dans un bord simple, l'angle tourné entre deux pas consécutifs vaut 60°·t avec t ∈ {−2,…,2} (pas de demi-tour), et la somme des t sur un tour vaut 6. On prend w(j+1)−w(j) = t : c'est le mot de X, unique à l'identification près (ajouter 6 revient à décaler j de p).
(3) *Critère.* Si une suite w' de période p (w'(j+p) = w'(j)+6) décrit le même bord et a tous ses incréments ≥ −2, c'est le mot de X. En effet chaque incrément est congru à t modulo 6 ; il vaut t+6k avec k ≥ 0, car t−6 ≤ −4 ; les deux sommes valent 6, donc tous les k sont nuls.

**Lemme B.** Soit X de N triangles et de périmètre p = p(N), w son mot, a son type. Toute inversion de w relie des lettres de différence 1 ou 2, et N = A(a) − 2 inv(w).
*Preuve.* Soit K le plus petit hexagone convexe du réseau (côtés parallèles aux eᵢ, longueurs ≥ 0) contenant X, h son périmètre. X touche ses six côtés. Alors N ≤ h²/6 par (2), donc h > p−2 par (1), et h ≥ p−1.
Soit Pᵢ un sommet du réseau, commun à X et au côté i de K. Le bord de X rencontre P₀, P₁, …, P₅ dans cet ordre, avec égalités possibles entre indices consécutifs. En effet X et K sont deux disques, X ⊂ K. Si trois de ces points sont distincts, relions-les à un point O intérieur à X par trois arcs disjoints tracés dans X. L'ordre cyclique des arcs autour de O est à la fois l'ordre des trois points sur le bord de X et sur celui de K. L'ordre sur ∂K est celui des côtés ; les côtés i et i+3 sont sur des droites distinctes, donc P_i ≠ P_{i+3}. Si P_i = P_{i+2}, le côté i+1 est réduit à ce point, donc P_{i+1} aussi. S'il n'y a que deux points distincts, l'ordre est clair. Si P_i = P_{i+1}, le segment entre eux est vide. Le long de K, on va de Pᵢ à Pᵢ₊₁ par m pas eᵢ puis n pas eᵢ₊₁, m, n ≥ 0, et la somme de ces longueurs est h. Le segment du bord de X de Pᵢ à Pᵢ₊₁ a une longueur ≥ m+n : la forme linéaire f avec f(eᵢ) = f(eᵢ₊₁) = 1, donc f(eᵢ₊₂) = f(eᵢ₋₁) = 0 et f = −1 sur les deux autres, vaut m+n sur le déplacement et ≤ 1 sur chaque pas. La somme des longueurs est p ≤ h+1. Donc tous les segments sont de longueur m+n, sauf au plus un, de longueur m+n+1. Dans le premier cas toutes les lettres sont i ou i+1. Dans le second, une seule lettre a f = 0 : elle vaut i−1 ou i+2, les autres i ou i+1.
Relevons les lettres du segment i (i ∈ ℤ, un tour ajoute 6) dans {i−1,…,i+2}. Inversions dans un segment : les lettres sont prises dans {i,i+1,i+2} ou {i−1,i,i+1}, donc différence ≤ 2. Entre un segment i et un segment suivant j ≥ i+1 : sans lettre exceptionnelle, la première lettre est ≤ i+1 ≤ j ≤ la seconde, pas d'inversion. Si la première est i+2, la seconde est ≥ i+1 ; si la seconde est j−1 ≥ i, la première est ≤ i+1. Différence ≤ 1. (Les deux exceptionnelles à la fois : c'est la même à un ou plusieurs tours près, pas d'inversion.) En particulier les incréments sont ≥ −2, et par (3) ce relèvement est le mot de X.
Trions le mot par échanges de lettres voisines inversées (b,a) → (a,b), b−a ∈ {1,2}. Chaque échange supprime une inversion, n'en crée pas, et augmente l'aire orientée de l'aire du parallélogramme (e_a, e_b), soit 2 triangles. On finit sur le bord de H(a), d'aire A(a). ∎

**Lemme C.** Réciproquement soit a de fermeture nulle, Σaᵢ = p = p(N), A(a) = N+2k, k ≥ 0. Tout mot v de type a avec inv(v) = k est le mot d'un ensemble X de N triangles et de périmètre p.
*Preuve.* Tant qu'un mot a une inversion, il a une descente w(j) > w(j+1), et échanger ces lettres enlève exactement une inversion. D'où une chaîne u₀, …, u_k = v, u₀ croissant, inv(u_j) = j. On montre par récurrence que u_j est le mot d'un ensemble X_j de N_j = A(a)−2j triangles et de périmètre p. Noter que N ≤ N_j ≤ A(a) ≤ p²/6 donne p(N_j) = p par (1) et la parité ; les lemmes A et B s'appliquent donc à X_j.
j = 0 : X₀ = H(a), d'aire ≥ N ≥ 1, donc hexagone convexe non dégénéré ; incréments ≥ 0, critère (3).
j → j+1 : on échange des lettres consécutives s < t de u = u_j en (t,s). Comme u est un mot de bord, t−s ∈ {1,2}. Soit R le losange porté par e_s et e_t, du côté de X_j. Si t−s = 1, l'angle intérieur vaut 120° et R est formé des deux triangles de cet angle : R ⊂ X_j. Si t−s = 2, l'angle vaut 60° et contient un triangle T de X_j ; l'autre triangle T' de R est de l'autre côté du troisième côté de T. Si T' ∉ X_j, les trois côtés de T sont au bord, T est isolé, X_j = T par connexité et N_j = 1, impossible car N_j = N_{j+1}+2 ≥ 3. Donc R ⊂ X_j.
Soit Y = X_j ∖ R, de N_{j+1} ≥ N ≥ 1 triangles. Les deux arêtes e_s, e_t du bord disparaissent ; les deux autres côtés de R deviennent des arêtes de bord, ou disparaissent s'ils étaient déjà au bord. Donc P(Y) ≤ p, et P(Y) ≥ p(N_{j+1}) = p : égalité, et les arêtes de bord de Y sont exactement les pas de la marche u_{j+1}. Par le lemme A, ce bord est une courbe simple, que la marche fermée u_{j+1} parcourt en passant une fois par chaque arête, Y à gauche. Incréments : si x, s, t, y sont consécutifs dans u, ceux de u_{j+1} sont t−x = (s−x)+(t−s) ≥ −1, s−t ≥ −2, y−s = (y−t)+(t−s) ≥ −1 ; critère (3) : u_{j+1} est le mot de Y. ∎

Les lemmes B et C, et le fait que le mot détermine X à translation près, donnent : c(N) = Σ_a #{mots de type a à (A(a)−N)/2 inversions}.

**Lemme D (série des mots).** Si p = Σaᵢ ≥ 1, Σ_w q^{inv(w)} = (1−q^p) ∏ᵢ 1/(q)_{aᵢ}, somme sur les mots de type a.
*Preuve.* Pour p = 1 il y a un seul mot et la série vaut 1. Soit p ≥ 2, et S̃_p l'ensemble des bijections σ : ℤ → ℤ avec σ(j+p) = σ(j)+p et σ(1)+…+σ(p) = p(p+1)/2, et inv(σ) le nombre d'inversions modulo la période. Découpons ℤ en blocs consécutifs, le bloc numéro i+6m ayant aᵢ éléments (pour i = 0,…,5). À σ on associe le mot w(j) = numéro du bloc de σ(j). Pour une bijection σ avec σ(j+p) = σ(j)+p, la somme σ(1)+…+σ(p) est congrue à p(p+1)/2 modulo p, et décaler j d'un cran la change de p : à identification près, chaque mot a donc un seul décalage normalisé. Au-dessus d'un mot, σ est déterminé par l'ordre des valeurs dans chaque bloc, soit une permutation de S_{aᵢ} pour chaque i, choisies indépendamment. Deux valeurs de blocs différents sont inversées dans σ si et seulement si leurs lettres le sont dans w ; deux valeurs d'un même bloc si et seulement si elles le sont dans la permutation. Donc Σ_σ q^{inv σ} = (Σ_w q^{inv w}) ∏ᵢ [aᵢ]!, avec [m]! = (q)_m/(1−q)^m, série des inversions de S_m.
La formule de Bott (Björner-Brenti, Electron. J. Combin. 3(2) R18, cor. 4.7 ; l'inversion y est la longueur, prop. 3.1 [C, lu par extraction automatique de la page]) donne Σ_σ q^{inv σ} = ∏_{i=1}^{p−1} (1+…+q^i)/(1−q^i) = [p]!/(q)_{p−1}. Le quotient vaut (q)_p / ((q)_{p−1} ∏(q)_{aᵢ}). ∎

**Fin.** Ici k = (A(a)−N)/2 < (p²−(p−2)²)/12 = (p−1)/3 < p par (1) : le facteur 1−q^p ne change pas le coefficient. ∎

## 5. Preuve des corollaires
**Corollaire 2.** Une rotation de 60° transforme un optimum en optimum. Si c(N) = 1, l'optimum est invariant (à translation près), donc son type a est (s,…,s) ; p = 6s et A = 6s². Alors le terme de a dans le théorème 1 est [q^k] 1/(q)_s⁶ avec k = (6s²−N)/2, qui vaut au moins 6 si k ≥ 1 (déjà 6 façons d'utiliser des parts égales à 1). Donc k = 0 et N = 6s². Réciproquement, si N = 6s², p = 6s et A(a) ≤ p²/6 = N, avec égalité seulement pour l'hexagone régulier (calcul ci-dessous). Le terme vaut 1.
*Calcul.* Posons x = a₀+a₁ = a₃+a₄, y = a₁+a₂ = a₄+a₅, z = a₂+a₃ = a₅+a₀. Alors p = x+y+z et, pour un certain d, a₀ = (x+z−y)/2+d, a₂ = (y+z−x)/2+d, a₄ = (x+y−z)/2+d, a₁ = (x+y−z)/2−d, a₃ = (x+z−y)/2−d, a₅ = (y+z−x)/2−d. En développant : p²/6 − A(a) = 2d² + ((x−y)²+(y−z)²+(z−x)²)/3. C'est nul si et seulement si d = 0 et x = y = z, donc tous les aᵢ sont égaux.

**Corollaire 3.** *Majoration.* Il y a au plus (p+1)³ types a, et chaque terme est ≤ [q^k] ∏_{j≥1}(1−q^j)^{−6}. Or log ∏(1−e^{−jt})^{−1} = Σ_m 1/(m(e^{mt}−1)) ≤ π²/(6t). Donc le coefficient est ≤ exp(π²/t + kt) = exp(2π√k) pour t = π/√k. Comme k < (p−1)/3 < (√(6N)+1)/3, log c(N) ≤ 2π √(√(6N)/3) + O(log N) = 2π(2/3)^{1/4}N^{1/4} + O(log N).
*Minoration.* N = 6s²−4s+2 : N est pair, √(6N) > 6s−2 car 6N = (6s−2)²+8, donc p(N) = 6s pour s ≥ 1. Le type (s,…,s) a k = 2s−1. Le terme est ≥ ∏ de six nombres de partitions d'entiers ⌊k/6⌋ ou ⌈k/6⌉ ≤ s (toutes leurs parts sont ≤ s). Par Hardy-Ramanujan [S, citation classique non relue : log(nombre de partitions de n) ~ π√(2n/3)], log c(N) ≥ 6π√(2k/18)(1+o(1)) = 2π√k(1+o(1)), avec k ~ 2s ~ √(6N)/3. ∎ La convergence est très lente : le rapport vaut encore 4,62 à N = 5282.

## 6. Vérifications
- `scripts/tm.cpp` compte tous les polyiamants fixes par aire et périmètre, sans hypothèse de forme (totaux comparés à A001420 pour N ≤ 8). Accord avec le théorème pour les 40 valeurs de N couvertes (N ≤ 38, 40, 42) : `python3 scripts/formule.py 100 scripts/table-brute-16.txt`.
- `scripts/mots.py` : lemme D vérifié en engendrant les mots, 1 724 types, jusqu'à 7 inversions ; corollaire 2 pour N ≤ 2 000.

- Relecture séparée (`relecture/`), programmes écrits indépendamment : énumération directe N ≤ 23 ; matrice de transfert sur **tous** les ensembles, même non connexes ou troués, 92 valeurs (N ≤ 88, puis 90, 92, 94, 96) ; 41 445 formes reconstruites depuis leurs mots pour N ≤ 60. Aucun désaccord.

## 7. Dépendances et point fragile
Tout repose sur la formule de p(N) [C] et sur la formule de Bott [C], contrôlées par calcul. Le corollaire 3 utilise aussi Hardy-Ramanujan [S]. Point le plus fragile de la preuve : l'ordre des points Pᵢ dans le lemme B. Autre point fragile : l'antériorité (Zenodo 25238134 et Harary-Harborth 1976, non lus en entier). Ce qui ferait changer d'avis : un N où un comptage brut diffère.

## 8. Complément : compter à rotation et réflexion près
On note c*(N) le nombre d'optima à isométrie près. Pour abréger, (x;t)_n = ∏_{i=0}^{n−1}(1−x tⁱ). Les séries F_r et S_a ci-dessous se calculent terme à terme.

**Théorème 4 [P, sous la formule de Macdonald pour la partie finie, S].** c*(N) = (c + 2F₁ + 2F₂ + F₃ + 3R₀ + 3R₁)/12, avec p = p(N), c = c(N) et :
- F₁ = [q^{(6s²−N)/12}] (1−q^s)/(q)_s si p = 6s, sinon 0 ;
- F₂ = Σ_{x+y=p/3} [q^{(x²+4xy+y²−N)/6}] (1−q^{p/3})/((q)_x(q)_y) si 3 | p, sinon 0 ;
- F₃ = Σ_{x+y+z=p/2} [q^{(2(xy+yz+zx)−N)/4}] (1−q^{p/2})/((q)_x(q)_y(q)_z) si p est pair, sinon 0 ;
- R₀ = Σ [q^{(A(a)−N)/2}] S_a sur les types a = (a₀,a₁,a₂,a₃,a₂,a₁) fermés de périmètre p, blocs échangés {a₁,a₂}, blocs centraux {a₀,a₃} ;
- R₁ = même somme sur a = (x,x,y,x,x,y), 4x+2y = p, blocs échangés {x,x,y}, blocs centraux {0,0}.

(Un exposant négatif ou non entier donne 0.) Pour des blocs centraux b, b', on pose m = ⌊b/2⌋, t = q si b est pair et q³ si b est impair, de même m', t' ; n = m + m' + somme des blocs échangés ; et

S_a = (q²;q²)_n (−t;q²)_n (−t';q²)_n / [ (t t' q^{2n−2};q²)_n · ∏_{échangés u} (q²;q²)_u · (q²;q²)_m (−t;q²)_m · (q²;q²)_{m'} (−t';q²)_{m'} ].

*Preuve.* Formule de Burnside pour les 12 isométries agissant sur les optima à translation près. Par le théorème 1 il suffit de compter les mots fixes.
**Rotation de 60°·r**, r | 6 (r = 1, 2, 3). Elle change w en w+r. Le mot est fixe si w(j+e) = w(j)+r pour un e ; en itérant 6/r fois, e = pr/6. Alors w est un mot de période e à r lettres par période, chaque inversion compte 6/r fois, et le lemme D (même preuve avec r blocs par période au lieu de 6) donne la série. Les aires sont celles des types (s,…,s), (x,y,x,y,x,y), (x,y,z,x,y,z). Il y a deux rotations d'ordre 6, deux d'ordre 3, une d'ordre 2.
**Réflexions.** Une réflexion envoie e_i sur e_{ρ−i} et renverse le sens de parcours ; le mot devient κ − w(−j), κ = ρ+3. Le mot est fixe si w(e−j) + w(j) = κ pour un e (unique pour κ donné). Un décalage de j change e d'un nombre pair, donc chaque mot fixe a un seul représentant avec e ∈ {0, 1}. Les types vérifient a_i = a_{κ−i}. Conjuguer par une rotation change κ de 2 : trois réflexions ont κ pair (R₀), trois ont κ impair (R₁).
Comme au lemme D, on remplace les lettres par des blocs : on obtient les bijections σ de S̃_p qui commutent à une symétrie, σ(e−j) = E−σ(j). Les blocs centraux sont centrés sur les deux centres de symétrie des valeurs, κ/2 et κ/2+3. Un bloc central de taille impaire a un élément central, placé forcément au centre de symétrie correspondant des positions, donc e est pair. Inversement, si e est pair, la position e/2 est fixe, sa lettre vaut κ/2 et le bloc central est impair. Donc e est pair si et seulement si b est impair, et de même pour e+p et b'. Si κ est impair il n'y a pas de lettre centrale : e et e+p sont impairs et p est pair. On numérote les valeurs pour que E = e ; la normalisation de la somme est alors automatique, σ(j)−j étant antisymétrique. Ces σ forment un groupe de Coxeter de type affine C̃_n, n étant le nombre de paires échangées par période. Ses générateurs sont : deux échanges voisins symétriques (inv augmente de 2) ; l'échange au centre, qui augmente inv de 1 s'il n'y a pas d'élément central et de 3 s'il y en a un (retournement de trois valeurs). Chacun de ces générateurs, appliqué à une montée, augmente inv exactement de son poids ; et tout σ non trivial a une descente de ce type. inv est donc la longueur pondérée par les poids q², t, t'. La formule de Macdonald (Math. Ann. 199, 1972, non lue ; quotient affine énoncé dans Hanusa et Savage, arXiv 1708.01136, éq. (4.1) [C] ; partie finie B_n [S], vérifiée par calcul) pour C̃_n à poids t, u = q², t' est ∏_{i=0}^{n−1} (1+uⁱt)(1+uⁱt')(1+u+…+uⁱ)/(1−u^{n−1+i}tt').
On divise par la série des permutations internes des blocs : ∏_{i<b}(1+u+…+uⁱ) pour un bloc échangé, ∏_{i<m}(1+uⁱt)(1+u+…+uⁱ) pour un bloc central (cas fini de la même formule). Les puissances de 1−u se compensent et on obtient S_a. ∎

Valeurs (N = 1, 2, …) : 1, 1, 1, 3, 4, 1, 1, 4, 11, 1, 2, 15, 1, 4, 19, 1, 4, 36, 1, 9, 68, 3, 19, 1.

*Vérification* : `python3 scripts/libres.py 120 45` engendre les mots et compte directement les classes pour N ≤ 45, sans désaccord ; la somme est divisible par 12 pour N ≤ 120. Seconde relecture (`relecture2/`) : énumération géométrique sans mots pour 44 valeurs de N (tout N ≤ 28, puis jusqu'à 59), 1 004 types symétriques comptés directement, formule de Macdonald testée pour n ≤ 5. Aucun désaccord.

**Observation [calculé, N ≤ 600].** c*(N) = 1 exactement quand N est le plus grand entier de périmètre p(N).
