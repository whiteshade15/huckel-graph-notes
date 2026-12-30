# Robustesse de concentration et réactions inverses : deux questions d'un article récent

Cyrus White (whiteshade15), 30 décembre 2026.

> **Réserves.** Textes, preuves, programmes et relectures ont été produits avec une IA (Claude) ; aucun spécialiste humain ne les a relus. Aucune affirmation de nouveauté. **Pour la question (1), une réponse antérieure existe d'après son titre** : Z. He, « Stable positive equilibria can lose absolute concentration robustness under weak reverse completion », Zenodo 24777399, notice retirée le 18/12/2026 dont nous n'avons pas pu lire le contenu [S]. Nous ne revendiquons donc aucune priorité sur le théorème 2. Rien trouvé sur la question (3). Zenodo n'a répondu qu'en partie.

Statuts : [P] prouvé ici, [C] cité et lu, [S] source lue en résumé seulement, [G] conjecturé.
Source : S. Peng, C. Deng, Y. Zou, R. Li, « How far does absolute concentration robustness survive weak reverse reactions? », arXiv 2612.01996v2, 3/12/2026 [C, §§ 1 à 5 et 8 lus]. Notations de l'article.

## 1. Le cadre
Un réseau a une concentration robuste (ACR) en A si a = a* à tout état stationnaire positif. Le mécanisme de Shinar et Feinberg demande des réactions sans inverse. L'article ajoute à chaque réaction sans inverse une réaction inverse de constante ε fois un nombre positif (« complétion »), et étudie, le long d'un rayon de totaux conservés λc_0, λ ≥ λ_1, le plus grand Λ_δ(ε) tel que |a − a*| ≤ δa* à tous les états stationnaires positifs pour λ ≤ Λ_δ(ε). Si cette fenêtre est finie et tend vers l'infini, alors Λ_δ(ε) ~ K ε^{−γ}, γ rationnel > 0 (théorème 5.1 de l'article [C]).
- **Question (3)** : « Which exponents γ occur when all complexes have total stoichiometry at most two? »
- **Question (1)** : « Under the Shinar–Feinberg hypotheses, do the stable positive steady states of a completion satisfy |z_i − a*| = O(ε) uniformly on compact sets of totals? »

**Théorème 1 [P] (question 3).** Tous les rationnels strictement positifs, et eux seuls. Pour m, k ≥ 1, il existe un réseau de déficience un, vérifiant les hypothèses de Shinar et Feinberg, à complexes d'au plus deux molécules, et un rayon tels que Λ_δ(ε) ~ K ε^{−m/k} pour tout 0 < δ < 1.

**Théorème 2 [P] (question 1).** Non, même avec au plus deux molécules par complexe et un état a* stable. Le réseau
 B → A, A + B → 2B, A + Y ⇄ E, B + Y ⇄ C_1, C_1 + Y ⇄ C_2, C_2 + Y ⇄ C_3 (constantes 1, inverses des deux premières de constante ε)
vérifie les hypothèses de Shinar et Feinberg, avec a* = 1. Aux totaux T = 18, U = 38, intérieurs à l'ensemble permis, il a pour tout ε petit deux états stationnaires positifs asymptotiquement stables : l'un avec a = 1, l'autre avec a → (√513 − 21)/2 ≈ 0,825.

**Complément [P].** Dans le réseau du théorème 4.3 de l'article, les deux états « en trop » sont stables eux aussi (§ 3b). L'introduction de l'article dit au contraire que cette obstruction « uses steady states that are not stable » ; ce n'est vrai que de l'état proche de a*.

## 2. Preuve du théorème 1
**Le réseau.** M = m + k. Espèces A, B, Y = Y_1, Y_2, …, Y_m, C_1, …, C_M ; on pose C_0 = B.
- B → A et A + B → 2B, constantes 1 (le réseau minimal de l'article, a* = 1) ;
- Y + Y_{j−1} ⇄ Y_j pour 2 ≤ j ≤ m ;
- C_{j−1} + Y ⇄ C_j pour 1 ≤ j ≤ M, toutes les constantes 1.
Chimiquement : Y s'associe jusqu'à m unités, et B en fixe jusqu'à M. La complétion ajoute A → B et 2B → A + B, de constante ε.

*Déficience.* Le réseau minimal a 4 complexes, 2 classes de liaison, rang 1 : déficience 1. Chaque réaction réversible ajoute 2 complexes nouveaux, 1 classe et 1 au rang (espèce nouvelle Y_j ou C_j) : la déficience reste 1. B et A + B sont non terminaux et diffèrent par A. Totaux conservés : T = a + b + Σ_j c_j et U = Σ_{j≤m} j y_j + Σ_{j≤M} j c_j. Comme A compte dans T, l'ACR est non triviale.

*États stationnaires.* Y_m n'apparaît que dans la dernière réaction de sa chaîne, qui a donc un flux net nul ; de proche en proche toutes les réactions réversibles ont un flux net nul : y_j = y^j, c_j = b y^j. Le bilan de A donne, comme dans l'article (éq. 3.2),
 a = b(1 + εb)/(ε + b), a − 1 = ε(b² − a)/b, (1)
et a croît strictement avec b. Avec S(y) = Σ_{j=0}^M y^j et q(y) = Σ_{j=1}^m j y^j :
 T = a + b S(y), U = q(y) + b y S'(y). (2)
*Unicité.* À T fixé, (2) donne b, donc a, fonction strictement décroissante de y. Alors b y S'(y) = (T − a) · yS'(y)/S(y), où T − a > 0 croît et où yS'/S (nombre moyen de Y fixés) croît strictement de 0 à M. Donc U croît strictement de 0 à +∞ avec y : chaque classe T, U > 0 contient exactement un état stationnaire positif. Pour ε = 0, a = 1 et le même argument donne exactement les totaux T > 1, U > 0.

*Le rayon.* (T, U) = λ(1, M + 1), λ ≥ λ_1 = 2, intérieur à cet ensemble. On suppose ε ≤ 1.
(i) U − M T = λ et (2) donnent λ = q(y) + b Σ_j (j − M) y^j − M a ≤ q(y), et q(y) ≤ U = (M + 1)λ. Donc y → ∞ quand λ → ∞, uniformément en ε, et y ≤ q(y) ≤ (M + 1)λ reste borné si λ l'est.
(ii) b ≤ T/S(y) = λ/S(y) ≤ q(y)/S(y) ≤ m, car m ≤ M. Par (1), a ≤ 1 + εb ≤ 1 + εm. Le bord supérieur 1 + δ de la bande n'est donc jamais dépassé si εm ≤ δ.
(iii) Quand λ → ∞, yS'/S = M − O(1/y) et 0 < a ≤ 1 + m, donc q(y) = (M + 1)λ − (λ − a)(M − O(1/y)) = λ(1 + o(1)) uniformément en ε : y ~ (λ/m)^{1/m}, et
 b = (λ − a)/S(y) ~ λ (λ/m)^{−M/m} = m^{M/m} λ^{−k/m}, uniformément en ε. (3)
*La sortie.* a ≥ 1 − δ équivaut à b ≥ b_−, racine positive de εb² + δb − ε(1 − δ) = 0, et b_− ~ ε(1 − δ)/δ. Sur tout compact de λ ≥ 2, b = (λ − a)/S(y) est minoré par une constante > 0 (pour εm ≤ 1/2, λ − a ≥ 1/2 et y est borné), donc > b_− pour ε petit. Avec (3), pour tout η > 0 et ε assez petit, b > b_− tant que λ ≤ (1 − η)Λ*, et b < b_− en λ = (1 + η)Λ*, où
 Λ* = m^{(m+k)/k} (δ/(1 − δ))^{m/k} ε^{−m/k}.
Donc Λ_δ(ε) ~ Λ*. L'exposant est m/k. Le théorème 5.1 de l'article exclut les autres valeurs. ∎

*Idée.* Dans l'article, l'exposant m/k demande une réaction à m ou k molécules. Ici deux assemblages successifs font baisser le B libre comme λ^{−k/m}, et c'est la réaction A → B, d'erreur −εa/b, qui casse la robustesse.

## 3. Preuve du théorème 2 (contre-exemple proposé par le relecteur, revérifié en calcul exact par `contre_exemple.py`)
*Structure.* 12 complexes, 6 classes, rang 5 : déficience 1. B et A + B sont non terminaux et diffèrent par A. Totaux : T = a + b + e + c_1 + c_2 + c_3, U = y + e + c_1 + 2c_2 + 3c_3 ; l'ACR en A est non triviale. À ε = 0 les états positifs sont a = 1, e = y, c_j = b y^j ; en (b, y) = (1, 2) on a (T, U) = (18, 38), et le jacobien de (b, y) → (T, U) y vaut 93 ≠ 0 : point intérieur.
*L'état a = 1.* (a, b, y, e, c_1, c_2, c_3) = (1, 1, 2, 2, 2, 4, 8) est stationnaire pour tout ε. À ε = 0, le polynôme caractéristique sur la classe est z⁵ + 21z⁴ + 152z³ + 466z² + 547z + 93, et ses cinq mineurs de Hurwitz sont > 0 : stable, et encore stable pour ε petit.
*L'autre état.* À ε = 0 il y a un état de bord b = c_1 = c_2 = c_3 = 0, e = ay, y = a + 20, a² + 21a − 18 = 0, soit a = (√513 − 21)/2 < 1. Sa jacobienne est triangulaire par blocs. Bloc (a, y, e) sur la classe : −(1 + a + y) < 0. Bloc (b, c_1, c_2, c_3), noté N : hors diagonale ses termes sont ≥ 0, il est irréductible, et ses sommes de colonnes sont (a − 1, 0, 0, 0) ≤ 0, non toutes nulles ; ses valeurs propres sont donc de partie réelle < 0, et −N^{−1} a tous ses termes > 0. L'état est hyperbolique stable. Par les fonctions implicites il se prolonge pour ε petit en un état stable, et (b, c_1, c_2, c_3) = −N^{−1}(εa, 0, 0, 0)ᵀ + O(ε²) > 0 : l'état est positif. Or a → 0,825 ≠ a*. ∎
La règle est générale : un état de bord stable, que les réactions inverses poussent vers l'intérieur, devient un état positif stable loin de a*.
Limite pratique : la convergence vers cet état est lente (plus grande partie réelle environ −1,8·10⁻⁵).

### 3b. Le réseau du théorème 4.3 de l'article
Réseau : 2B + C → A + 2C, A + 2B + C → 4B, B ⇄ 2A, constantes 1, inverses des deux premières de constante ε. Champ f v + g w, v = (1, −2, 1), w = (2, −1, 0), f = b²c(1 − a) + ε(b⁴ − ac²), g = b − a², total T = a + 2b + 3c [C, preuve du théorème 4.3]. Sur la classe, b = a² et c(a) = (T − a − 2a²)/3 ; les états stationnaires sont les zéros dans ]0, A_T[ de F(a) = a⁴c(1 − a) + ε(a⁸ − ac²).
La jacobienne sur la classe, dans la base (v, w), est J = [[D_v f, D_w f],[D_v g, D_w g]], avec D_v g = −2 − 2a et D_w g = −1 − 4a. En dérivant f le long de la courbe g = 0 de la classe, on trouve **det J = 3F'(a)** aux états stationnaires (identité contrôlée par `verif.py`).
*Petit état.* Fixons T > 3. F(a)/a = a³c(1 − a) + ε(a⁷ − c²) =: G(a) a pour dérivée
 G' = 3a²c(1 − a) − a³c + a³(1 − a)c' + ε(7a⁶ − 2cc'), c' = −(1 + 4a)/3 < 0.
Il existe a_0 > 0, ne dépendant que de T, tel que G' > 0 sur ]0, a_0], pour tout ε > 0 : les trois premiers termes sont 3a²c(0)(1 + O(a)), le reste est > 0. De plus G(0) < 0, et G(a_0) > 0 pour ε petit. Il y a donc exactement un zéro dans ]0, a_0[ ; il vérifie a³ ~ εc(0) = εT/3, et F' = aG' > 0 : det J > 0. Enfin D_v f = f_a − 2f_b + f_c → 0 quand a, ε → 0 (car b = a² → 0), donc la trace tend vers −1. L'état est linéairement stable, et |a − a*| → 1 : la réponse à la question (1) est non.
*Grand état.* Près de A_T, c → 0, a → A_T > 1. G' = a³(1 − a)c' + O(c) + O(ε) > 0 : zéro unique, det J > 0. La trace tend vers −1 − 4A_T + A_T⁴(1 − A_T) < 0. État stable aussi. L'état proche de a* = 1 est une selle [C, remarque 4.4]. ∎
Le petit état est très faiblement stable (det J → 0) ; le grand est le témoin le plus net. Ce réseau a des complexes de 4 molécules et son état a* est déjà instable à ε = 0 : le théorème 2 évite ces deux réserves.

## 4. Vérifications
`python3 verif.py` (sympy et mpmath, 50 chiffres, 4 min, sortie attendue `verif.txt`) : déficience 1, au plus deux molécules et ACR non triviale pour sept couples (m, k) ; bilans complets de toutes les espèces nuls ; fenêtre calculée comparée à K ε^{−m/k} jusqu'à ε = 10^{−18} ; valeurs propres du §3b pour T = 4 et 10. `python3 contre_exemple.py` : §3, en exact, puis suivi du second état jusqu'à ε = 10^{−12}.
Relecture adverse séparée du 30/12/2026 (même famille d'IA, pas un humain ; programmes dans `relecture/`) : aucune erreur grave ; preuves refaites, équations différentielles intégrées directement, mêmes états trouvés.

## 5. État de l'art et points fragiles
- Cherché le 30/12/2026, deux fois : OpenAlex, Zenodo (partiel, serveur saturé), tickets et code GitHub, arXiv, web. Question (1) : la notice retirée citée en tête. Question (3) : aucune réponse trouvée. Le sujet est très récent et suivi par des équipes aidées par IA : un doublon peut paraître à tout moment. Ne rien trouver ne prouve pas la nouveauté.
- Vu : dépôt Lean des auteurs (github.com/kuhaizhongdebailanren/AIM272_lean, 7/12/2026), qui formalise le théorème 4.3 et le théorème 5.2 ; rien sur ces deux réponses. Voisins, vus en résumé seulement [S] : arXiv 2605.11389 (ACR et bistabilité dans des cycles futiles à enzymes bifonctionnelles) ; arXiv 2307.04186 (coexistence d'ACR et de plusieurs états, taille minimale) ; arXiv 2611.38052 (réseaux faiblement réversibles sans ACR non triviale), titre seul ; Zenodo 25643232, titre seul, et 25633664. D'après ces résumés, aucun ne traite des exposants de la question (3).
- Question (1) : « compact » est lu comme compact à l'intérieur de l'ensemble des totaux permis. Au bord, la réponse serait non pour une raison banale.
- La difficulté est faible : la question (3) demande une construction, pas une théorie.
- L'énoncé compte les molécules par complexe, pas le nombre d'espèces : le réseau en a 2(m + 1) + k.
- L'exclusion des exposants irrationnels repose sur le théorème 5.1 de l'article (preuve lue, non refaite).
