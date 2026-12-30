# Combien de pics peut avoir la capacité calorifique d'un système à N niveaux ?

Cyrus White (whiteshade15), 30 décembre 2026. Suite de `variance.md` (même lemme 1).
Statuts : [P] prouvé ici, [C] cité et lu, [S] source lue en résumé seulement, [G] conjecturé.

> **Réserves.** Textes, preuves, programmes et relectures ont été produits avec une IA (Claude) ; aucun spécialiste humain ne les a relus. Aucune affirmation de nouveauté. **Résultat partiel.** Prouvé pour n + 1 niveaux d'énergie : au plus 2 pics pour trois niveaux ; en général au plus n(n + 3)/2 − 1 pics, et 2n − 1 si les niveaux sont équidistants (§ 8). Le cas général reste **ouvert** : nous conjecturons n pics, sans preuve pour n ≥ 3. Di Cera et Chen 1993 et plusieurs articles payants n'ont pas pu être lus (liste dans `variance.md`, § 8).


## 1. Énoncé précis
Système canonique à n + 1 niveaux d'énergie DISTINCTS E_0 < … < E_n, de dégénérescences (ou poids) réelles a_i > 0. Avec t = 1/(k_B T) > 0 et P(t) = Σ a_i e^{−E_i t}, la capacité calorifique est C/k_B = y(t) = t² (ln P)''(t). C est analytique, > 0, non constante, et tend vers 0 quand T → 0 et T → ∞. Un pic est un maximum local ; il est automatiquement strict et isolé. Les pics sont les mêmes en T, en 1/T ou en ln T, car ce sont des changements de variable monotones. (Ce n'est pas vrai pour C/T.) On note τ = ln t.

**Conjecture [G].** C a au plus n pics.

**Théorème C [P] (à hauteur égale).** Pour tout ℓ > 0, C/k_B − ℓ change de signe au plus 2n fois sur T > 0. Donc l'ensemble {C/k_B > ℓ} a au plus n intervalles (si une vallée touche exactement ℓ, on applique la borne à ℓ + ε, avec ε assez petit pour que les intervalles supposés dépassent encore ℓ + ε) : on ne peut pas avoir n + 1 pics séparés par des vallées qui descendent toutes au-dessous d'une hauteur ℓ que tous les pics dépassent.

**Théorème D [P] (trois niveaux).** Pour n = 2, énergies et dégénérescences quelconques, C a au plus deux pics. Plus généralement la schwarzienne de P'/P s'annule au plus 2 fois sur R (conjecture 4 de `variance.md` pour n = 2).

Ce qui reste ouvert : n ≥ 3 avec des pics en « escalier », dont une vallée est plus haute qu'un autre pic. Pour n = 1, le théorème C prouve la conjecture.

## 2. Antériorité
- de Souza, Paupitz, Seridonio, Lagos, arXiv 1504.07525 [C pour les passages cités, lus par un outil de lecture] : « two or even three (in this case a four energy levels is required) peaks », en passant, sans preuve.
- Cejnar et Stránský, arXiv 1612.00613 [C, même réserve] : potentiel à 5 plateaux, « a sequence of up to 4 local maxima » observée ; à 3 plateaux, « 1 or 2 local maxima ». C'est l'observation la plus proche du théorème D ; ni preuve ni borne.
- Recherches web et OpenAlex (« number of peaks », « multilevel Schottky », « double peak three-level ») : aucun théorème trouvé. Cela ne prouve pas la nouveauté.

## 3. Preuve du théorème D
Soient les exposants −p, 0, q (p, q > 0) après translation de l'énergie, et A = a_0' e^{−pt}, B = a_2' e^{qt} (poids du milieu normalisé à 1). P = 1 + A + B et W = PP'' − P'² = p²A + (p+q)²AB + q²B, β = W/P². Soit r = β^{−1/2} = P/√W. Alors r'' = R/W^{5/2} avec
R = P''W² − P'W'W + P(¾W'² − ½WW'').
R est une somme de termes c_ij A^i B^j, c'est-à-dire d'exponentielles d'exposants e_ij = −pi + qj. Pour k réel, (e^{−kt}R)'' = e^{−kt} Σ c_ij (e_ij − k)² A^i B^j. Quitte à changer t en −t, p ≥ q ; par homogénéité, q = 1.
**Affirmation.** Avec k = 0 si 1 ≤ p ≤ 3/2 et k = 2 − p si p ≥ 3/2, la somme Σ c_ij (e_ij − k)² A^i B^j est > 0 pour TOUS A, B > 0.
On l'écrit r_0 + r_1 B + r_2 B² + r_3 B³, r_j polynôme en A et p. `trois_niveaux.py` vérifie en entiers exacts : r_0 > 0, 4 r_0 r_2 − r_1² > 0 (donc r_0 + r_1B + r_2B² > 0) et r_3 > 0. Chaque positivité est lue sur des coefficients tous positifs après une substitution qui envoie l'intervalle de p sur z ≥ 0 (l'extrémité p = 1 est testée à part), sauf deux trinômes traités par discriminant. Chaque polynôme testé a un terme constant en z, donc la positivité vaut aussi en z = 0.
Donc e^{−kt}R est strictement convexe et R, donc r'', s'annule au plus 2 fois. Un extremum de C = t²/r² est un zéro de t r' − r, de dérivée t r''. Par Rolle, au plus 3 zéros sur t > 0. Comme C croît depuis 0 puis finit par décroître vers 0, au plus 2 maxima. ∎

## 4. Preuve du théorème C
**Le flot.** Fixons ℓ > 0, k = 1 + ℓ, et E_0 = 0. Si P_s = tP'' + kP', alors u = ln P vérifie u_s = t(u'' + u'²) + k u', et y = t²u'' vérifie (identité contrôlée par `trois_niveaux.py`)
 t y_s = y_ττ + (k − 3 + 2t u') y_τ + 2y (y − ℓ). (2)
Les constantes 0 et ℓ sont donc solutions, et z = y − ℓ vérifie une équation parabolique LINÉAIRE : t z_s = z_ττ + (…) z_τ + 2y z.
Une somme d'exponentielles reste une somme d'exponentielles : pour s = −σ, E_i(σ) = E_i/(1 − σE_i) et a_i(σ) = a_i (1 − σE_i)^{−k}, pour 0 ≤ σ < 1/E_n. Les énergies restent distinctes et ordonnées, E_0 reste nulle.
**Monotonie.** Le nombre de changements de signe de z décroît (au sens large) quand s croît. C'est la preuve du lemme 1 : pour σ dans un compact de [0, 1/E_n), y → 0 uniformément quand t → 0 et t → ∞, donc z < 0 près des deux bords, et les coefficients sont bornés entre les deux.
**Explosion.** Quand σ → 1/E_n, M = E_n(σ) → ∞, tandis que E_i(σ) → F_i = E_i/(1 − E_i/E_n) et a_i(σ) → b_i = a_i (1 − E_i/E_n)^{−k} pour i < n. Le poids du dernier niveau est cM^k, c = a_n E_n^{−k}. Soient Q le système limite à n niveaux (F_i, b_i), et y_Q sa capacité.
**Récurrence sur n.** Pour n = 0, y = 0 : aucun changement. Supposons le théorème vrai pour n − 1, et qu'un système à n + 1 niveaux ait plus de 2n changements pour une hauteur ℓ. C'est une condition ouverte en (a, E, ℓ). Gardons b et F fixes et bougeons un peu ℓ, en posant a_i = b_i(1 − E_i/E_n)^{1+ℓ} : on peut supposer que ℓ n'est pas une valeur critique de y_Q (il y en a un nombre fini). Alors y_Q = ℓ n'a que des solutions simples, au plus 2(n − 1). Montrons que pour M grand le système à n + 1 niveaux a au plus 2(n − 1) + 2 changements, ce qui contredit la monotonie. Soit t_M = (k + 4) ln M / M et x = tM.
- *t ≥ t_M.* Le poids relatif du niveau n est O(M^k e^{−x}) et modifie y et y_τ de O(x³ M^k e^{−x}) → 0, uniformément. Le passage de (a_i(σ), E_i(σ)) à (b_i, F_i) donne aussi une convergence uniforme de y et y_τ. Donc y − ℓ y a exactement autant de changements que y_Q − ℓ, et y(t_M) < ℓ.
- *0 < t < t_M.* Ici Q désigne le système des n premiers niveaux à σ fini, qui converge uniformément vers le système limite ; si n ≥ 2, V_Q(0) > 0. Soit π la probabilité du niveau n, m_Q et V_Q la moyenne et la variance de l'énergie sur les autres. Alors y = π(1 − π) x² (1 − m_Q/M)² + (1 − π) t² V_Q, avec π/(1 − π) = c M^k e^{−x}/Q(t). Le premier terme y_1 vérifie d ln y_1/dx = 2/x − (1 − 2π)(1 + O(1/M)) + O(1/M²).
 · Là où π ≥ 1/2 : cette dérivée est > 0, car 2/x ≥ 2/((k+4) ln M). Le second terme est croissant aussi : 1 − π croît, et d(t²V_Q)/dx = (2tV_Q + O(t²))/M ≥ 0 pour t petit. Donc y croît strictement, de 0 à une valeur ≥ (1/4 + o(1)) x_0², où π(x_0) = 1/2 et x_0 ~ k ln M → ∞ : exactement un passage par ℓ.
 · Là où π < 1/2 : x > x_0 → ∞. En un point où y = ℓ, le second terme est O(t_M²) → 0, donc π(1 − π) x² → ℓ, π → 0, et dy/dx → −ℓ < 0. Tous les passages se font en descendant : au plus un.
Au total au plus 2(n − 1) + 2 = 2n. ∎

## 5. Pourquoi la preuve ne donne pas la conjecture complète
Dérivée en τ, (2) contient au point critique le terme −(1/t)·2y(y − ℓ). Montée et descente s'entendent ici en t = 1/T (c'est l'inverse en T). Ce terme empêche la naissance de paires pic-vallée sur une montée si y ≤ ℓ, et sur une descente si y ≥ ℓ ; on peut choisir ℓ au cours du temps, mais une montée à palier haut suivie d'une descente à palier bas demande deux choix opposés en même temps. Les autres flots du même type (P_s = (α + γt)P'' + …) ne lèvent pas ce conflit. C'est une constatation, pas une preuve d'impossibilité.

## 6. Tests
Conjecture générale : environ 19,7 millions d'évaluations flottantes archivées pour n = 2 à 6 et 8 (`relecture/`), puis 22,9 millions pour n = 1 à 8 (`relecture2/`). Aucune violation réelle : 4 dépassements signalés par la seconde recherche, dus à des nombres trop petits pour l'ordinateur ; 3 recalculés à 400 chiffres respectent la borne, le quatrième (n = 1) est couvert par le théorème C.
Théorème D : comptage exact sur 1 048 systèmes à trois niveaux, jamais plus de 2 zéros. Certificat refait avec un programme séparé.
Théorème C : 2 785 départs suivis le long du flot, aucune baisse en remontant ; exactement deux passages de plus que le système réduit dans 2 784 cas, le dernier seulement pour M très grand.
Relecture adverse séparée du 30/12/2026 (même famille d'IA, pas un humain) : aucune erreur grave, corrections intégrées.

## 7. Point le plus fragile
La nouveauté : rien trouvé, mais les articles payants ne sont pas lus. Ensuite, la récurrence du théorème C (passage à la limite M → ∞) est l'étape la plus délicate ; si elle tombait, C tomberait, pas D.

## 8. Ajout du 30/12 au soir : une borne finie pour tout n (relu séparément le 30/12, aucune erreur)
Soit A = Λ + Λ l'ensemble des sommes de deux énergies, |A| son nombre d'éléments : 2n + 1 pour des niveaux équidistants, au plus (n + 1)(n + 2)/2 en général.

**Théorème E [P].** Comptons les pics de C pour T > 0 et ceux de la même formule pour T < 0 (t < 0). Leur total est au plus |A| − 1. Donc C a au plus |A| − 2 pics pour T > 0 : 2n − 1 pour des niveaux équidistants, n(n + 3)/2 − 1 en général.
Preuve. Prenons des exposants λ_i réels croissants, β = W/P², W = Σ_{i<j} a_i a_j (λ_i − λ_j)² e^{(λ_i + λ_j)t}. Soit A' ⊂ A l'ensemble des sommes à i < j ; les deux extrêmes de A n'y sont pas. Pour ε petit, C_ε = ε^{−2}(e^{εt/2} − e^{−εt/2})² β tend vers t²β avec ses dérivées sur tout compact. Son numérateur a, autour de chaque μ de A', les coefficients w, −2w, w (w > 0) aux exposants μ − ε, μ, μ + ε, et 0 ailleurs. Ajoutons δ > 0 au dénominateur P² aux exposants μ ± ε, puis δ → 0. Le lemme V de `../titration-buffer-maxima/note.md` (exposants réels) borne les virages de ce rapport par ceux de la suite des quotients de coefficients : 0 aux deux extrémités, > 0 en μ ± ε, < 0 en μ de A', 0 aux points intérieurs de A hors de A'. Les valeurs > 0 forment donc au plus |A| − 1 blocs, d'au plus deux termes chacun : au plus |A| − 1 maxima, soit au plus 2|A| − 3 changements de signe. Les signes alternés de (t²β)' persistent pour ε et δ petits, et C croît d'abord et décroît à la fin : au plus |A| − 1 maxima sur R. Comme C > 0 s'annule en 0 et tend vers 0 à l'infini, il y en a au moins un pour t < 0. ∎
Portée : borne finie simple, plus faible que la conjecture (n pics). Pour comparaison, compter les zéros du numérateur de C' comme polynôme exponentiel donne 3n − 1 au total pour des niveaux équidistants, contre 2n ici.

**Observation [G].** Le total T > 0 et T < 0 n'a jamais dépassé n + 1 (n = 1 à 4, 2,7 millions d'évaluations flottantes, `total_pics.cpp` ; relecteur : n = 2 à 5, 9,85 millions, maximum exactement n + 1). Cela découlerait de la conjecture 4 (schwarzienne) : avec r = β^{−1/2}, h = t r' − r a pour dérivée t r'', donc au plus 2n − 1 zéros de h' et 2n zéros de h.

**Pourquoi l'outil ne suffit pas.** Le facteur t² n'est pas une fonction de x ; l'approcher par des exponentielles ajoute deux exposants par terme de W et double la borne.
