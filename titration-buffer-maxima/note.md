# Une solution contenant N sites acides a au plus N zones tampons

Cyrus White (whiteshade15), 30 décembre 2026.

> **Réserves.** Textes, preuves, programmes et relectures ont été produits avec une IA (Claude) ; aucun spécialiste humain ne les a relus. Aucune affirmation de nouveauté. **Ces énoncés découlent en quelques lignes d'un théorème connu** (diminution de la variation pour les bases totalement positives : Carnicer, Goodman et Peña 1995). L'idée « autant de maxima que de sites » est déjà écrite ailleurs, sans preuve. Deux sources importantes n'ont pas pu être lues : Asuero 2007 (doi 10.1080/10408340701266238) et Di Cera et Chen 1993 (doi 10.1016/S0006-3495(93)81033-6) ; l'énoncé peut s'y trouver.

Statuts : [P] prouvé ici, [C] cité et lu, [S] source lue en résumé seulement, [G] conjecturé.

## 1. Énoncés
Des espèces j = 1, …, J fixent de 0 à n_j ligands (ou protons), avec P_j(x) = Σ_i a_{ji} x^i, tous les a_{ji} > 0, x = activité du ligand libre, t = ln x. N = Σ n_j ≥ 1. Coopérativité permise. L'état (j, i) donne un signal réel quelconque f_{ji} (la concentration de l'espèce j y est comprise). Le signal total est S(t) = Σ_j Σ_i f_{ji} a_{ji} x^i / P_j(x).

**Théorème 1 [P].** Pour tout k ≥ 1, la dérivée S^{(k)} (en t), si elle n'est pas nulle, change de signe au plus kN − 1 fois. En particulier, tracé contre ln x, le signal change de sens au plus N − 1 fois et a au plus 2N − 1 inflexions.

**Théorème 2 [P].** Prenons f_{ji} = c_j i, c_j > 0 : S est la quantité de ligand fixée et β = S' le pouvoir tampon.
(a) Sans l'eau, β a au plus N maxima locaux.
(b) Avec l'eau, β + A x + B/x (A, B > 0) a au plus N maxima locaux, et la courbe de titrage a au plus 2N + 1 inflexions.
Mélange quelconque, concentrations quelconques, sites coopératifs ou non. Exclus : dilution, activités non idéales, et toute association entre espèces (dimères, complexes polynucléaires, précipités).

**Toutes ces bornes sont atteintes**, pour tout N et toute répartition des sites [P, §3] : kN − 1, N maxima, et 2N + 1 avec l'eau.
Lecture : k maxima mesurés entre deux pH imposent au moins k sites au total dans la solution.

**Remarque : des exposants non entiers.** Pour une espèce d'exposants réels Λ = {λ_0 < … < λ_n}, S'' change de signe au plus |Λ + Λ| − 2 fois, où Λ + Λ est l'ensemble des sommes de deux éléments. Pour Λ = {0, …, n} c'est 2n − 1. Pour Λ = {0, 1, 5} c'est 4, valeur atteinte (`real_exponents.py`).

## 2. Ce qui était connu, ce qui est à nous
- **Lemme V ci-dessous : connu.** Diminution de la variation pour les bases totalement positives : Carnicer, Goodman, Peña, Adv. Comput. Math. 3 (1995) 375-394 [S] ; Pitolli 2003, §4, exemple 1 (https://ictp.acad.ro/jnaat/journal/article/download/2003-vol32-no1-art10/Pitolli-pdf) [C, lu par le relecteur avec un outil de résumé]. Le cas k = 1 du théorème 1 en est l'application directe pour une espèce. (Derbazi, arXiv 2502.13136, th. 4.6, énonce la même chose avec une preuve qui nous paraît incomplète.)
- **L'idée « autant de maxima que de sites » est déjà écrite, sans preuve** : Bordbar, Saadati, Sohrabi, Acta Biochim. Pol. 2004 (https://abp.ptbioch.edu.pl/index.php/abp/article/download/3529/2587), nombre de maxima de la capacité de fixation « equal to the number of the binding sets » ; H. Kalka, aqion.de (https://www.aqion.de/sd/38?page=7), 2N + 1 points d'équivalence identifiés aux extremums de β. Ce sont des égalités attendues pour des constantes écartées, pas des bornes prouvées [C, même réserve de lecture].
- **Les théorèmes 1 et 2 en sont des corollaires courts** : il suffit d'écrire S^{(k−1)} sur le dénominateur commun (ΠP_j)^k et d'appliquer le lemme V. L'énoncé et cette remarque n'ont pas été trouvés ailleurs, mais la difficulté mathématique est faible.
- Cas n ≤ 2 connus : Stokes 1963 [S] ; H. C. Jung, Zenodo 25141035 et 25640402 (décembre 2026) [S].
- Kalka, « Polyprotic Acids and Beyond », Chemistry 2021, 3, 454 [C pour la première partie, le reste vu par un résumé automatique] : pas de borne trouvée.
- Slučiak, arXiv 1509.09277 [C, même réserve] : inflexions de la moyenne de Lehmer, borne n(n + 4)(n − 1)/6 − 1 pour n termes ; la remarque ci-dessus donne n(n + 1)/2 − 2, égale pour n = 2 et meilleure ensuite.
- Dérivées de courbes de Bézier rationnelles (arXiv 2303.16156) [C, même réserve] : le dénominateur commun est une idée courante ; pas de compte de signes.
- Non lus : Asuero 2007, Crit. Rev. Anal. Chem. 37(4), doi 10.1080/10408340701266238 (PRIORITÉ, revue critique du sujet) ; Rilbe 1993, pouvoir tampon des protolytes trivalents (PubMed 8375349) ; Di Cera et Chen 1993 et la liste du §8 de `../heat-capacity-peaks/variance.md` ; Carnicer, Goodman, Peña 1995.
- Cherché : web, OpenAlex, issues GitHub, Zenodo (partiel, serveur saturé), avec les mots du titrage, des courbes de Bézier, de l'équation de Burgers et du bruit gaussien. Ne rien trouver ne prouve pas la nouveauté.

## 3. Preuves
**Lemme V.** Soient M ≥ 1, b_0, …, b_M > 0, ρ_0, …, ρ_M réels non tous égaux, D = Σ b_i x^i, r = Σ ρ_i b_i x^i / D. Alors r' = dr/dt change de signe au plus autant de fois que la suite des différences ρ_i − ρ_{i−1}, donc au plus M − 1 fois.
Preuve (autre que celle des sources citées).
*Réduction.* Un nombre fini de signes alternés de r' persiste si l'on bouge un peu les ρ_i. On remplace les différences nulles par de petites différences du signe d'une voisine non nulle : on les suppose toutes ≠ 0.
*Flot.* On remplace b_i par b_i e^{i² s}. Avec m = D'/D, r_s = r'' + 2m r', donc v = r' vérifie v_s = v'' + 2m v' + 2m' v, équation linéaire à coefficients continus. De plus
 v D² = Σ_{i<j} b_i b_j (j − i)(ρ_j − ρ_i) x^{i+j}.
Pour s dans un compact, v a près de +∞ (resp. −∞) le signe de ρ_M − ρ_{M−1} (resp. ρ_1 − ρ_0), uniformément. L'argument de Sturm (lemme 1 de `../heat-capacity-peaks/variance.md`, où n'importe quels signes constants aux bords conviennent) : le nombre de changements de signe de v ne croît pas avec s.
*Départ s = −σ, σ grand.* Le terme (i, j) est de l'ordre de e^{h_i + h_j}, h_i = i t − σ i². Les deux plus grands h sont ceux des deux entiers les plus proches de t/(2σ), donc consécutifs. Le passage de la paire (i − 1, i) à la paire (i, i + 1) a lieu quand h_{i−1} = h_{i+1}, soit t = 2σi. Hors de fenêtres de largeur fixe R (R assez grand, indépendant de σ) autour de ces points, la paire dominante donne le signe de v ; dans la fenêtre, v D² divisé par le terme (i, i + 1) tend, avec sa dérivée, vers α(ρ_i − ρ_{i−1}) e^{−2(t − 2σi)} + γ(ρ_{i+1} − ρ_i), α, γ > 0, strictement monotone : un changement de signe si les deux différences sont de signes contraires, aucun sinon. Le total est le nombre de changements de signe des différences. ∎

**Théorème 1.** Soit Π = Π_j P_j : degré N, coefficients tous > 0 de 0 à N. S = Q/Π avec deg Q ≤ N. Par récurrence, S^{(l)} = R_l/Π^{l+1}, où R_l est un polynôme de degré ≤ (l + 1)N, car R_{l+1} = (θR_l)Π − (l + 1)R_l θΠ, θ = x d/dx. Le dénominateur Π^{l+1} a tous ses coefficients > 0 de 0 à M = (l + 1)N. Donc S^{(l)} est un rapport r du lemme V, avec ρ_i = coefficient de R_l divisé par celui de Π^{l+1}. Avec l = k − 1, S^{(k)} change de signe au plus kN − 1 fois. ∎
(Exposants réels : même preuve, le dénominateur P² ayant |Λ + Λ| exposants ; le lemme V vaut pour des exposants réels croissants, le point de passage étant σ(λ_{i−1} + λ_{i+1}) et l'exposant λ_{i+1} − λ_{i−1}.)

**Théorème 2.** (a) β = S' > 0, β → 0 aux deux bouts, donc β' est > 0 près de −∞ et < 0 près de +∞ ; au plus 2N − 1 changements, donc au plus N passages de + à −.
(b) β = R_1/Π². Posons B_ε = (x R_1 + (A x² + B)Π²) / (xΠ² + ε(1 + x^{2N+2})). Le dénominateur a tous ses coefficients > 0 de 0 à M = 2N + 2. Le lemme V donne au plus 2N + 1 changements de signe pour B_ε'. Quand ε → 0, B_ε' → (β + A x + B/x)' uniformément sur tout compact, et des signes alternés de la limite persistent pour ε petit : la limite a au plus 2N + 1 changements. Elle est < 0 près de −∞ et > 0 près de +∞, donc au plus N passages de + à −. ∎

**Bornes atteintes** (construction du relecteur). Prenons des sites indépendants à constantes très écartées : S est une somme de N marches logistiques c_i L(t − τ_i) (à une constante près), L = e^t/(1 + e^t), τ_{i+1} − τ_i → ∞. Près de τ_i, S^{(k)} tend, avec sa dérivée, vers c_i L^{(k)}, qui a k − 1 zéros réels simples (dérivées de la logistique : en y = L, L^{(k)} est un polynôme de degré k + 1 en y nul en 0 et 1, et Rolle, appliqué de proche en proche, donne k − 1 zéros dans ]0, 1[). Entre deux marches, S^{(k)} a le signe de (−1)^{k−1} c_i à droite de τ_i et celui de c_{i+1} à gauche de τ_{i+1} : un changement de plus si (−1)^{k−1} c_i c_{i+1} < 0, ce qu'on choisit. Total au moins N(k − 1) + (N − 1) = kN − 1. Pour k = 2 les c_i sont tous > 0 : N maxima. Avec l'eau, A et B assez petits ajoutent un changement de chaque côté, sans toucher les autres : 2N + 1. Une espèce à n sites indépendants de constantes distinctes a un polynôme de liaison à coefficients > 0 ; pour k impair, ou des signes c_i différents, les signaux f_{ji} conviennent (S est linéaire en eux). ∎

## 4. Vérification
`python3 exact.py` (sympy, graine 1, 10 s, sortie attendue `exact.txt`) : comptage exact des racines (Sturm) pour neuf compositions de N = 2 à 5, 40 ou 100 systèmes chacune. Aucune violation ; dans ce tirage au hasard, bornes atteintes pour S' (N ≤ 5), S'' et le cas avec eau (N ≤ 3).

Relecture adverse séparée du 30/12/2026 (même famille d'IA, pas un humain), programmes dans `relecture/` : aucune erreur grave ; 81 millions d'évaluations flottantes sur les 28 répartitions de N = 2 à 6 et 31 611 comptages exacts, aucun dépassement ; bornes atteintes exactement par la construction ci-dessus pour N ≤ 6 (k ≤ 4 si N ≤ 4, k ≤ 3 sinon, et avec l'eau).

## 5. Points fragiles
- La nouveauté : corollaire court d'un théorème connu ; un livre ou un article ancien de chimie analytique peut déjà contenir l'énoncé.
- Tout repose sur le lemme V : preuve par le flot relue ici, et énoncé connu par Pitolli 2003.
