# Combien de médiateurs pour des souches co-dépendantes, quand le milieu est alimenté ?

Cyrus White (whiteshade15), 30 décembre 2026.

> **Réserves.** Textes, preuves, programmes et relectures ont été produits avec une IA (Claude) ; aucun spécialiste humain ne les a relus. Aucune affirmation de nouveauté. Zenodo n'a répondu qu'en partie à la recherche d'antériorité. La réponse dépend de la définition : elle est « non » avec ż = 0, et « oui » avec ż ≥ 0 (proposition 4).

Statuts : [P] prouvé ici, [C] cité et lu, [S] supposé ou non lu, [G] conjecturé.

## 1. Question
Source [C] : M. Függer, T. Nowak, N. Vincent, arXiv 2612.37104v1 (22/12/2026), lue en entier avec le dépôt Lean des auteurs (BioDisCo/lean-CodependentMicrobialConsortia, commit 39374c1).

n ≥ 2 souches échangent m médiateurs, en action de masse. Chaque souche s a des phénotypes i. Réactions :
reproduction i + A_i → 2i ; production i + A_{i,p} → i + p ; interrupteur i + q → j (même souche, q = signal) ; poison i + x → ∅ ; disparition de toute espèce X → ∅ (constante δ_X > 0). Ici on ajoute l'**apport** ∅ → p, de débit σ_p ≥ 0.
Une configuration (y, z) ≥ 0 est *non déclinante* si ẏ ≥ 0 et ż = 0. Elle est *mixte* si au moins une souche est présente et une absente. Le réseau est *co-dépendant* s'il a une configuration non déclinante où toutes les souches sont présentes, et aucune mixte.

Sans apport, m ≥ n [C, théorème 2]. Avec apport, m ≥ n−1 [C, prouvé en Lean], et « It is open whether m ≥ n holds with a supply » [C, section 4].

## 2. Résultat
**Théorème 1 [P]. Non, au sens de l'article (ẏ ≥ 0 et ż = 0).** Pour tout n ≥ 2 il existe un réseau co-dépendant alimenté avec m = n−1. Le minimum avec apport est donc exactement n−1. C'est vrai aussi si l'on ne considère que les équilibres (ẏ = 0 et ż = 0). En revanche, si l'on définit la co-dépendance avec ẏ ≥ 0 et ż ≥ 0 (variante citée par l'article), m ≥ n reste vrai avec apport (proposition 4).

**Théorème 2 [P]. Mais seulement par réglage exact.** À structure de réseau fixée, avec m = n−1 et n ≥ 2, les constantes (vitesses, apports) pour lesquelles le réseau est co-dépendant sont dans un fermé de mesure nulle. Il faut même n égalités, une par souche.

**Théorème 3 [P]. Et seulement avec des médiateurs à double rôle.** On dit que p est *nourriture* si p figure dans un A_i (être consommé seulement pour une production ne compte pas), *poison* ou *signal* s'il figure dans une réaction de ce type. Si un réseau alimenté est co-dépendant avec m = n−1 et n ≥ 2, alors :
(i) chaque médiateur est apporté de l'extérieur (σ_p > 0) ;
(ii) chaque médiateur est poison ou signal pour au moins un phénotype ;
(iii) chaque médiateur qui n'est pas un signal est à la fois nourriture et poison ;
(iv) au moins un médiateur est à la fois nourriture et (poison ou signal) ;
(v) au moins un phénotype consomme moins d'une molécule de médiateur par reproduction (|A_i| = Σ_p A_{i,p} < 1). Avec des coefficients entiers, il se reproduit donc sans aucun médiateur.
Donc m ≥ n dès qu'aucun médiateur n'est à la fois nourriture et (poison ou signal), ou dès que tous les |A_i| ≥ 1.

**Proposition 4 [P].** Avec apport, n ≥ 2, et la co-dépendance définie par ẏ ≥ 0 et ż ≥ 0, on a toujours m ≥ n.

(La proposition 4, le point (v) et les exemples C et D viennent du relecteur ; revérifiés ici.)

*Convention des auteurs.* L'article n'interdit pas qu'un poison soit aussi une nourriture (« Any phenotype may produce or consume any mediator ») ; la documentation Lean écrit A_i ∈ R^{M∖P} (interdit), mais la structure `MINPS` ne l'impose plus, la condition étant déplacée dans la couche booléenne. Sous cette interdiction, l'exemple B ci-dessous (interrupteur, aucun poison) règle quand même la question ; et sans interrupteur, (iii) donne alors m ≥ n.

## 3. Preuve du théorème 1
Médiateurs p_1, …, p_{n−1}, apport de débit 1, toutes les disparitions de constante 1.
Souche s < n : s + p_s → 2s (constante 1) ; et, si s < n−1, s → s + p_{s+1} (constante 1).
Souche n, **exemple A** (poison) : n → 2n (constante n) ; n → n + p_1 (constante 2) ; n → n + p_j pour j ≥ 2 (constante 1) ; n + p_j → ∅ pour tout j (constante 1).
Souche n, **exemple B** (interrupteur) : le phénotype a a les mêmes réactions que n, sauf a + p_j → b au lieu de a + p_j → ∅ ; b → 2b (constante 1/2).

On note y_n la quantité de la souche n (A) ou de a (B). Dans les deux cas :
- ẏ_s = y_s (z_s − 1) pour s < n ; ẏ_n = y_n (n − 1 − Σ_j z_j) ; en B, ḃ = y_n Σ_j z_j − b/2 ;
- ż_1 = 1 − z_1 − y_1 z_1 + y_n (2 − z_1) ;
- ż_j = 1 − z_j − y_j z_j + y_{j−1} + y_n (1 − z_j) pour 2 ≤ j ≤ n−1.

*Toutes présentes.* y = 1, z = 1, et b = 2(n−1) en B : toutes les dérivées sont nulles.

*Aucune mixte.* Soit une configuration non déclinante. Si y_j > 0 (j < n), alors z_j ≥ 1. Si y_j = 0, ż_j = 0 donne z_1 = 1 + y_n/(1+y_n) ou z_j = 1 + y_{j−1}/(1+y_n). Donc z_j ≥ 1 pour tout j.
— Si y_n > 0 : Σ z_j ≤ n−1, donc tous les z_j valent 1. Alors ż_1 = 0 donne y_1 = y_n et ż_j = 0 donne y_j = y_{j−1} : toutes les souches sont présentes.
— Si y_n = 0 : ż_1 = 0 donne z_1 (1+y_1) = 1. Si y_1 > 0, z_1 < 1, exclu ; donc y_1 = 0. De proche en proche, y_{j−1} = 0 donne y_j = 0. En B, ḃ ≥ 0 donne b = 0. Toutes sont absentes. ∎

*Équilibres.* L'état complet est un équilibre, et tout équilibre est non déclinant : aucun n'est mixte.

Contrôle : `python3 verif.py` (numpy et z3-solver, quelques secondes, sortie attendue `verif.txt`) reconstruit les équations depuis la liste des réactions, vérifie l'état pour n ≤ 10, et le solveur exact z3 exclut chaque état mixte pour n = 2, 3, 4.

## 4. Outils
À médiateurs z fixés, ẏ_s = M_s(z) y_s, où M_s(z) a des coefficients hors diagonale ≥ 0. On écrit M_s(z) = D_s(z) + Σ_q z_q K_{s,q} : D_s diagonale (reproduction, poisons, disparition), K_{s,q} de colonnes de somme nulle (interrupteurs). Soit λ_s(z) sa plus grande partie réelle de valeur propre : c'est une valeur propre, avec un vecteur propre ≥ 0 non nul.
**(a)** Il existe y ≥ 0 non nul avec M_s(z) y ≥ 0 si et seulement si λ_s(z) ≥ 0. (⇐ : le vecteur propre. ⇒ : e^{tM} y ≥ y pour t ≥ 0, donc pas de décroissance exponentielle.)
On note Y_s(z) l'ensemble de ces y de somme 1 : convexe, compact, à graphe fermé en z.
**(b)** Soit z⁰_p = σ_p/δ_p. Soit e_s(y_s, z) le vecteur d'échange de s ; il est linéaire en y_s. ż = 0 équivaut à Σ_s e_s(y_s, z) = L(z − z⁰), où L = diag(δ_p).
**(c)** Si le réseau est co-dépendant et m = n−1, toute configuration non déclinante complète vérifie z = z⁰, et ses vecteurs v_s = e_s engendrent R^m avec Σ v_s = 0 pour seule relation (à un facteur près). [Les relations entre les v_s sont constantes, C, étape 1 de la preuve du théorème 2 ; comme n > m il y en a une non nulle.]
**(d) Lemme K.** Si D est diagonale réelle et K a des coefficients hors diagonale ≥ 0 et des colonnes de somme nulle, t ↦ λ(D+tK) décroît (au sens large) sur t ≥ 0. (Résultat attribué à Karlin [S] ; preuve ici.) D'abord, D ↦ λ(D+K) est convexe : λ(D+K) = lim (1/t) log tr e^{t(D+K)}, et par la formule de Trotter la trace est limite de sommes à coefficients ≥ 0 d'exponentielles de fonctions linéaires de D, donc de fonctions log-convexes. Ensuite h(u) = λ(uD+K) est convexe et h(0) = λ(K) = 0, donc h(u)/u croît sur u > 0 ; or h(u)/u = λ(D + K/u). Le cas t = 0 suit par continuité.

**Lemme clé.** Si le réseau est co-dépendant et m = n−1 ≥ 1, il existe r > 0 tel qu'aucun z ≥ 0 avec 0 < |z − z⁰| < r ne vérifie λ_s(z) ≥ 0 pour toutes les souches s.
*Preuve.* Soit P = Π Y_s(z⁰) (convexe compact, non vide par (c) et (a)), et ∂Δ le bord du simplexe des poids w ≥ 0, Σ w_s = 1. Pour y ∈ P et w ∈ ∂Δ, Φ(w) = Σ w_s e_s(y_s, z⁰) ≠ 0 : sinon (w_s y_s, z⁰) serait non déclinante et mixte. Donc Φ envoie ∂Δ (une sphère de dimension m−1) dans R^m∖{0}, avec un degré indépendant de y ∈ P. Pour la configuration complète donnée, (c) dit que l'application affine Φ est injective sur le simplexe et s'annule en un point intérieur : le degré vaut ±1. Par compacité, |Φ| ≥ c > 0 sur P × ∂Δ. Comme les Y_s sont à graphe fermé, pour z assez proche de z⁰ et y_s ∈ Y_s(z), l'application Φ_{y,z} est à distance < c d'une Φ_{y',z⁰}, donc évite 0 et a encore le degré ±1. Elle atteint alors toutes les directions. Si z ≠ z⁰ et tous les λ_s(z) ≥ 0, choisissons y_s ∈ Y_s(z) et w ∈ ∂Δ tel que Φ_{y,z}(w) = κ L(z − z⁰), κ > 0. La configuration (w_s y_s/κ, z) est non déclinante et mixte : contradiction. (Pour m = 1, ∂Δ a deux points et « degré ±1 » signifie que leurs images sont de signes opposés.) ∎

## 5. Preuve du théorème 2
On montre que λ_s(z⁰) = 0 pour toute souche s. On a λ_s(z⁰) ≥ 0 par (c) et (a). Supposons λ_s(z⁰) > 0. Soit B une petite boule cubique autour de z⁰, coupée par z ≥ 0, où λ_s > 0. Pour ε > 0 petit, soit f(z, y) = L(z⁰ − z) + ε e_s(y, z). La correspondance (z, y) ↦ {proj_B(z + f(z, y))} × Y_s(z) est à valeurs convexes non vides et à graphe fermé : elle a un point fixe (Kakutani). Sur les faces de B éloignées de z⁰, f pointe strictement vers l'intérieur pour ε petit ; sur z_p = 0, f_p ≥ 0. Donc f = 0 au point fixe, et (εy, z) est non déclinante avec la seule souche s : mixte car n ≥ 2. Contradiction.

Or z⁰ ne dépend pas des disparitions des phénotypes, et ajouter t à toutes celles de la souche s change λ_s(z⁰) en λ_s(z⁰) − t. Chaque droite de cette direction coupe donc {λ_s(z⁰) = 0} en un point au plus : cet ensemble fermé est de mesure nulle (Fubini). ∎

## 6. Preuve du théorème 3
Soit une configuration complète ; z = z⁰ par (c).
(i) Si σ_p = 0, z⁰_p = 0, personne ne consomme p : les coordonnées (v_s)_p sont ≥ 0 et de somme nulle, donc nulles, et les v_s n'engendrent pas R^m. Contradiction.
(ii) Si p n'est ni poison ni signal, augmenter z_p seul ne fait qu'augmenter des termes diagonaux : tous les λ_s restent ≥ 0, contre le lemme clé.
(iii) Soit p non signal. Il est poison par (ii). S'il n'est pas nourriture, diminuer z_p seul (possible, z⁰_p > 0) ne fait qu'augmenter des termes diagonaux : même contradiction.
(iv) Sinon, multiplions par 1−τ (τ > 0 petit) les z_q de tous les poisons et signaux ; il y en a par (ii). Les nourritures ne changent pas, les termes de poison augmentent, et les interrupteurs sont tous multipliés par 1−τ : par le lemme K, tous les λ_s restent ≥ 0. Même contradiction.
(v) Supposons tous les |A_i| ≥ 1. Pour τ > 1 et y ≥ 0, la coordonnée i de M_s(τz⁰)y − τ M_s(z⁰)y vaut k_i (z⁰)^{A_i} (τ^{|A_i|} − τ) y_i + (τ − 1) δ_i y_i ≥ 0. Donc tous les λ_s(τz⁰) ≥ 0, avec z⁰ ≠ 0 par (i) : même contradiction. ∎

*Le seuil 1 est exact.* Exemple D (n = 2, m = 1, apport 1, disparitions 1) : s + p → 2s (1) ; t + ½p → 2t (3) ; t + p → ∅ (2) ; t → t + p (5). État complet : p = 1, s = 3/2, t = 1.
*Un médiateur peut n'être qu'un signal, à côté d'un autre à double rôle.* Exemple C (n = 3, m = 2, médiateurs p et q, apports 1, disparitions 1 sauf a : 2). Souche 1 : a → 2a (1), b → 2b (3/2), a + p → b (1), b + q → a (1), b → b + q (2). Souche 2 : e + q → 2e (1). Souche 3 : c → 2c (2), d → 2d (1/2), c + p → d (1), c → c + p (2). État complet : p = q = 1, a = 1, b = 2, e = 2, c = 1, d = 2. Les états mixtes de C et D sont exclus par z3 (`verif.py`).

**Preuve de la proposition 4.** L'étape 1 de l'article reste valable : les relations entre les v_s d'un état complet sont constantes, donc m ≥ n−1. Si m = n−1, les v_s engendrent R^m et Σ v_s = 0. On écrit (1, …, 1) = Σ w_s v_s, avec w ≥ 0, w ≠ 0 et un w_s nul (on retranche aux coefficients leur minimum). À z inchangé, (w_s y_s) donne ẏ ≥ 0 et ż = L(z⁰ − z) + (1, …, 1), où L(z⁰ − z) est le ż de l'état complet, donc ≥ 0. Cet état est mixte : contradiction. ∎

## 7. Ce que cela veut dire
Avec un médiateur de moins que de souches, la co-dépendance est un équilibre au couteau : dans les exemples, changer la vitesse de reproduction de la souche n de n à n + 0,01 crée un état mixte, et n − 0,01 supprime l'état complet (vérifié exactement pour n = 2, 3). La borne m ≥ n est donc fausse à la lettre, mais vraie pour presque tout choix des constantes. Et une des souches doit pouvoir se reproduire presque sans médiateur : c'est la limite biologique la plus nette.

## 8. Limites
- Antériorité cherchée le 30/12 : OpenAlex, tickets et code GitHub, recherche web, dépôt des auteurs, Zenodo (réponses partielles). Un dépôt voisin (LyLyTM/mediator-lab) ne traite pas l'apport. Ne rien avoir trouvé ne prouve pas la nouveauté.
- Difficulté modérée : la réponse à la question est un petit exemple ; les théorèmes 2 et 3 sont le complément utile.
- La stabilité des états n'est pas étudiée. Hors modèle : contacts directs entre cellules, espace, oscillations.
- Point le plus fragile : l'argument de degré du lemme clé. S'il tombait, les points (ii) à (v) du théorème 3 tomberaient, pas le reste.
- Relecture adverse séparée du 30/12/2026 (même famille d'IA, pas un humain ; `relecture/`) : aucune erreur grave, corrections intégrées. Les compléments (v), proposition 4, C et D n'ont été relus que par l'auteur de la note.
