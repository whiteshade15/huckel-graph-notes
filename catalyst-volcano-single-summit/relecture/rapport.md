# Relecture adverse de « Pourquoi un volcan catalytique n'a qu'un sommet »
30 décembre 2026. Scripts et sorties : `t1` à `t6` (.py, .txt), `outils.py`, `t2lib.py` dans ce dossier.

## Verdict
Aucune erreur grave : les théorèmes 1 à 4 et les deux exemples tiennent. Une affirmation est fausse (X_S > 0 « toujours »), une justification est insuffisante (« deux sommets » dans l'exemple 5). La note peut être nettement renforcée : la question « ouverte » du § 6 se règle par une équivalence prouvée ci-dessous.

## 1. Erreurs graves
Aucune trouvée.

## 2. Erreurs mineures et corrections
1. **Théorème 2, « Si les s_j valent tous 1, X_S > 0 toujours » : faux.** La preuve ne donne X_S > 0 que si tous les X_i ≥ 0. Contre-exemple avec s = 1 et σ = (1,1,1) : 3* ⇌ 2* + C* ; * + A* + C* ⇌ 2* + C* ; A* + C* ⇌ 2A*. En θ = (0,26 ; 0,04 ; 0,70), B/(σr) = (1/2 ; 1/80 ; 1/100) : X = (0,943 ; −3,484 ; 3,541), X_S = −0,541. L'état est stable et c'est le seul état positif (élimination de Gröbner, puis racines numériques à 40 chiffres). Pour CO + O₂ (s = 1), X_S < 0 se produit aussi (jusqu'à −2 dans nos tirages), mais seulement sur des états instables dans nos tirages.
   **Correction, qui améliore l'énoncé :** pour des s_j quelconques, en multipliant la ligne j de (1) par s_j et en sommant, X_S = S · Σ_i P_i X_i / Σ_j s_j² θ_j, où P_i = Σ_j s_j a_ij > 0 est le nombre de sites consommés. Donc « tous les X_i ≥ 0 » entraîne X_S > 0 sans hypothèse sur les s_j. La condition X_S disparaît des théorèmes 1 et 2 : r = V ⇔ tous les X_i ≥ 0. Il faut P_i > 0 pour toute étape avec σ_i > 0 (pas d'étape purement gazeuse).
2. **Exemple 5, unicité et continuité.** L'unicité n'est vérifiée qu'en 59 points. « Ou simplement parce que la vitesse prend ces valeurs » ne suffit pas : trois valeurs ne donnent deux maxima que si l'état est unique et continu entre elles. **Lemme qui comble le trou** (toutes constantes, étape 3 réversible ou non, étapes 1 et 2 réversibles). Avec w, a, b affines en r, f(r) = k₃ab − k'₃w² − r est quadratique, f(0) > 0 si K global > 1, et f < 0 là où a ou b s'annule. Comme w croît, a + b décroît, donc a et b ne croissent pas tous les deux. Si leurs pentes sont de signes opposés, f est concave : une seule racine positive, avec f' < 0. Sinon f décroît strictement sur le domaine. L'état stationnaire est donc unique et régulier pour toutes les constantes, et r est analytique en x. Les trois valeurs suffisent alors, avec un point plus bas de chaque côté (r(0,10) < r(0,15) et r(2,5) < r(2,45), présents dans la grille).
3. **Les sommets sont ceux de la grille.** Sur une grille plus fine : t ≈ 0,17 (r ≈ 0,530) et t ≈ 2,43 (r ≈ 0,2537). Écrire « environ ».
4. **Hypothèse non écrite.** Le nombre d'espèces doit égaler le nombre d'étapes, c'est-à-dire que Σ s_jθ_j est la seule loi de conservation. Sinon aucun état n'est régulier, et au théorème 4 les égalités ne fixent pas u à c·s près. Il faut aussi, au théorème 4, que l'étape lente ait σ > 0 et consomme au moins une espèce de surface.
5. **Étapes irréversibles.** κ contient ln k'_i, qui vaut −∞ si k'_i = 0 : dire que ces coordonnées sont retirées. Les preuves passent alors sans changement.
6. **`verif.py`, partie 3.** Le titre dit « état trouvé par l'optimum convexe » : le code procède par bissection. Il ne teste que des chaînes m X_i ⇌ m X_{i+1} avec s = 1, ni produits de plusieurs sortes, ni espèces à plusieurs sites, ni inhibiteurs, ni k' = 0. `optimum.py` et `pics_LH.cpp` n'ont pas de sortie enregistrée et ne sont pas cités.
7. **Exemple 6, physique.** Cohérent (adsorptions exothermiques de −7 et −2, entropies d'adsorption négatives), mais les deux optima sont à T ≈ 0,60 et 2,70 : un facteur 4,5 en température absolue. À dire, car peu de catalyseurs couvrent cet intervalle.
8. **Exemple 5, physique.** Pentes de Brønsted 1/4, 1/2, 1/4 ; K_A et K_B de pente +1, étape 3 de pente −2, K global = 3 066 560 constant. Cohérent. L'écart entre les sommets est de 4 ln(2,43/0,17) ≈ 10,6 kT (0,27 eV à 300 K). « Ordinaires » est acceptable pour les pentes ; les préfacteurs ont été choisis pour obtenir l'effet.
9. **§ 3, sorte de sites.** Dire qu'un second sommet peut signaler « plusieurs sortes de sites » est trop vague : avec une seule route, deux sortes de sites peuvent au contraire supprimer le contrôle négatif (théorème C).
10. **§ 3, Eyring.** r/T n'est log-concave en 1/T que si toutes les constantes ont le facteur T. Une adsorption en T^{−1/2} (théorie des collisions) ne l'a pas.

## 3. Points attaqués qui tiennent
- **Théorème 1.** Convexité jointe, multiplicateurs, Σ X_i = 1 et étapes σ = 0 relus ligne à ligne. X_i et X_S comparés à des différences finies sur 5 mécanismes (dont un inhibiteur mixte, une adsorption bidentée et deux sortes de sites) : écart ≤ 1,5·10⁻⁵. V calculé par un solveur conique indépendant : ln V/r ≤ 7·10⁻⁸ dans les 195 cas à X ≥ 0, et > 0 dans les 105 cas à contrôle négatif (`t1`).
- **Théorème 2.** La preuve vaut pour une branche régulière. Aux replis, la branche n'est pas régulière et le théorème ne dit rien : l'hypothèse est nécessaire et bien écrite.
- **Théorème 3.** M-matrice juste, y compris pour k' = 0 (la somme de colonne reste > 0) et pour une étape qui consomme et produit la même espèce (la diagonale reste > 0, car la somme pondérée est > 0 et le reste ≤ 0). Existence, unicité, analyticité et « constante ou au plus un maximum » : justes. Recherche de contre-exemple : 2 372 mécanismes, dont 2 182 à produits de plusieurs sortes, s_j de 1 à 3, avec étapes irréversibles et inhibiteurs ; environ 700 000 états : min X_i = 2·10⁻⁶ > 0. 2 344 droites : dérivée seconde toujours < 0. 6 540 départs aléatoires convergents : jamais un second état (`t2`).
- **Théorème 4.** Juste. C'est le cas à une seule étape cinétique du théorème A.
- **Exemples 5 et 6.** Refaits en fractions exactes par un autre programme (`t3`) : mêmes valeurs aux trois points de l'exemple 5, deux sommets et un creux dans les deux cas.
- **Tafel.** Sens juste. ln r concave en surtension η veut dire que d ln j/dη décroît, donc que la pente de Tafel dη/d log j croît ou reste constante. Une pente qui diminue contredit le théorème 3.
- **Arrhenius.** Sens juste. ln r concave en 1/T veut dire que l'énergie apparente ne croît pas avec T. La courbe convexe est donc exclue.

## 4. Renforcements prouvés
Notations : C = étapes avec σ_i > 0 ; E = étapes équilibrées ; β_i = B_i/(σ_i r) ≥ 0, donc F_i = σ_i r(1 + β_i). Fait clé : θ > 0, β > 0 et r > 0 sont **libres** ; ils déterminent k et k'.

### Théorème A (caractérisation exacte ; répond à la question ouverte du § 6)
Mécanisme du cadre, autant d'étapes que d'espèces, toute étape de C consommant au moins une espèce de surface. Sont équivalents :
 (i) X_i ≥ 0 en tout état régulier, pour toutes les constantes k, k' > 0 ;
 (ii) il existe une matrice L ≥ 0 (espèces × étapes de C) avec a_C L = I et (a − b)_E L = 0.
Dans ce cas X_i > 0 partout, l'état stationnaire existe et est unique dès que K global > 1, et ln r est concave en κ. **Sans étape équilibrée, (ii) équivaut à : chaque étape consomme une seule sorte d'espèce et chaque espèce est consommée par une seule étape. C'est exactement la classe du théorème 3.**

*Sens de L :* la colonne i est un changement des ln θ, sans baisse, qui accélère la seule étape i et ne dérange aucun équilibre.

*(ii) ⇒ (i).* Les lignes de (1) s'écrivent Xᵀ M + νᵀ(a−b)_E = λ(sθ)ᵀ, avec M = a_C + diag(β)(a_C − b_C). Multiplions à droite par L : Xᵀ Q = λ w, où w = Lᵀ(sθ) > 0 et Q = I + diag(β)(I − b_C L). Hors diagonale, Q ≤ 0. Les lignes de (a−b)_E sont indépendantes, car la seule relation charge toutes les étapes de C ; leur noyau N_E a donc la dimension |C|, contient s et les colonnes de L, et a_C y est un isomorphisme d'inverse L. D'où L a_C s = s et Q(a_C s) = M s = a_C s > 0. Q est une M-matrice, Q⁻¹ ≥ 0 à diagonale > 0, et X = λ(Q⁻¹)ᵀw. Comme Σ X_i = 1, λ > 0 et X > 0. Le même calcul montre que tout état est régulier.
*Existence.* Sur {ρ ≥ ρ₀}, l'ensemble permis en u = ln θ est convexe fermé. Une direction de fuite d vérifie d ≤ 0 et a_C d ≥ 0, donc a_C d = 0, et d ∈ N_E ; donc d = 0. L'ensemble est compact et l'optimum est atteint avec θ > 0. Les conditions d'optimalité donnent, avec F_i > B_i, la même M-matrice : λ > 0 et tous les μ_i > 0, donc toutes les contraintes sont serrées. L'unicité se prouve comme dans la note.
*(i) ⇒ (ii).* Soit P une base de N_E. (1) Pour presque tout β, MP est inversible : dans det(MP), le coefficient de Π_{i≠l} β_i est le déterminant obtenu en gardant les lignes (a−b)_i P, i ≠ l, et a_l P. Les premières sont indépendantes (σ_l > 0), de noyau engendré par s, et a_l·s > 0 : il est non nul. (2) Pour un tel β, posons L(β) = P(MP)⁻¹ ; alors Xᵀ = λ(sθ)ᵀL(β). Quand θ parcourt l'orthant ouvert, L(β)ᵀ(sθ) parcourt un ouvert connexe. Par (i), ses composantes ont toutes le même signe hors de l'hyperplan « somme nulle » ; par connexité, L(β) ≥ 0 ou L(β) ≤ 0. Or L(β)(a_C s) = L(β)Ms = s > 0, donc L(β) ≥ 0. (3) La même égalité borne L(β)_{ji} ≤ s_j/(a_i·s). Faisons tendre β vers 0 : une valeur d'adhérence L ≥ 0 vérifie a_C L = I et (a−b)_E L = 0.
*Cas E = ∅.* a est carrée, ≥ 0, d'inverse ≥ 0 : fait classique, c'est une matrice monomiale. ∎

Test sans exception : 16 141 mécanismes tirés au hasard (2 à 4 espèces, s_j de 1 à 2), critère (ii) contre recherche d'un X_i < 0 : **0 désaccord** (`t2`, partie B). Le critère admet aussi les inhibiteurs formés de plusieurs espèces du cycle (p j + q l ⇌ I), au-delà du théorème 3.

### Théorème B (courbure exacte, et réciproque du théorème 2)
Le long d'un descripteur log-linéaire, en un état régulier (point = d/dx) :
 **d²ln r/dx² = − Σ_{i∈C} X_i β̇_i² / (β_i(1+β_i)) − (X_S/S) Σ_j s_jθ_j (d ln θ_j/dx)²**
(le terme i est absent si l'étape i est irréversible).
*Preuve.* ln k_i = ln σ_i + ρ + ln(1+β_i) − a_i·u et ln k'_i = ln σ_i + ρ + ln β_i − b_i·u sont affines en x : leurs dérivées secondes sont nulles. Multiplions la première par μ_iF_i = X_i(1+β_i), la seconde par −μ_iB_i = −X_iβ_i, et sommons (étapes équilibrées comprises). Avec (1) et Σ X_i = 1 : 0 = ρ̈ − λ Σ s_jθ_j ü_j + Σ X_i[(1+β_i)(ln(1+β_i))¨ − β_i(ln β_i)¨]. Le crochet vaut β̇_i²/(β_i(1+β_i)). Le bilan des sites dérivé deux fois donne Σ s_jθ_j ü_j = −Σ s_jθ_j u̇_j². ∎
*Conséquences.*
1. Constantes toutes > 0 : ln r est localement concave dans toutes les directions **si et seulement si** tous les X_i ≥ 0. Si X_i < 0, faisons varier β_i seul (d ln k_i/dx = 1/(1+β_i), d ln k'_i/dx = 1/β_i, les autres fixes) : ln r a une pente nulle et une courbure −X_i/(β_i(1+β_i)) > 0. **Tout mécanisme hors du critère (ii) a donc un descripteur log-linéaire où l'activité passe par un minimum local strict.** Réserve : ce descripteur change K global et n'a pas de pentes de Brønsted ordinaires. Un minimum local n'est pas encore « deux sommets ».
2. Si toutes les étapes de C sont irréversibles, d²ln r/dx² = −(X_S/S) Σ s_jθ_j u̇_j². Un X_i < 0 n'y crée aucune convexité ; seul X_S < 0 le peut. La réciproque du théorème 2 est donc fausse pour les mécanismes entièrement irréversibles.
Contrôle : écart ≤ 2·10⁻⁴ avec des différences finies d'ordre 2 sur 5 mécanismes (`t1`) ; minimum fabriqué pour Langmuir-Hinshelwood (`t5`, E).

### Théorème C (plusieurs sortes de sites, une route)
Bilans Σ_j s^q_jθ_j = S_q, chaque espèce sur une seule sorte de site, ces bilans étant les seules lois de conservation. Les théorèmes 1, 2 et B restent vrais avec un multiplicateur λ_q par sorte. Supposons que chaque étape (σ_i > 0) consomme **au plus une sorte d'espèce par sorte de site**, que chaque espèce soit consommée par une seule étape, et que K global > 1. Alors l'état stationnaire existe et est unique, X_i > 0, et ln r est concave.
*Preuve.* Pour chaque q, les lignes de (1) des espèces de sorte q et les étapes C_q qui les consomment donnent N_q μ_{C_q} = λ_q (s^qθ), avec N_q une M-matrice par le bilan de sites de la sorte q. Une étape qui produit une espèce de sorte q en consomme une ; hors C_q il n'y a donc aucun terme. Ainsi μ_{C_q} = λ_q·(vecteur > 0). Le graphe étapes-sortes de sites est connexe : sinon chaque composante aurait sa propre route. De proche en proche, tous les λ_q et μ_i ont le même signe, et Σ X_i = 1 le fixe. Existence et unicité : comme au théorème 3 (à l'optimum λ_q, μ_i ≥ 0 non tous nuls, donc tous > 0). ∎
**Conséquence chimique :** Langmuir-Hinshelwood *non compétitif* (A et B sur deux sortes de sites) n'a jamais deux sommets ; le *compétitif* peut en avoir deux (exemple 5). C'est un critère testable, et plus parlant que le théorème 3.
Contrôle : 1 317 mécanismes au hasard, min X_i = 5·10⁻⁸ > 0 (`t5`, C). La réciproque (caractérisation exacte à plusieurs sortes de sites) reste ouverte.

## 5. Est-ce connu ou évident ?
- **Évident pour un cycle linéaire** (chaque étape consomme et produit un seul exemplaire d'une espèce). La formule de King-Altman donne r = S(Πk − Πk')/(somme de monômes) : ln r est la somme d'un terme concave ln(e^A − e^B) et de moins un log-somme-exp. Il faut le dire. L'apport du théorème 3 commence avec les étapes non linéaires.
- **Théorème 4 : court.** Une étape lente et des équilibres font une vitesse divisée par une puissance d'une somme de monômes.
- **Théorème 1 : la technique est classique** (programmation géométrique, multiplicateurs). La convexité en ln des concentrations à flux imposé est dans arXiv 1501.02454 (consulté via un outil de lecture, pas lu en entier) ; ce texte ne traite ni la concavité en ln k, ni l'état stationnaire comme optimum.
- **X_S = Σ p_i X_i (s_j = 1) est très proche d'un fait publié.** J. Catal. 381 (2020) 53-62, DOI 10.1016/j.jcat.2019.09.044 (résumé lu seulement) : le degré de contrôle d'un intermédiaire est proportionnel à sa couverture, avec pour facteur la moyenne du nombre de sites pondérée par les degrés de contrôle. À citer.
- **Énergie apparente comme moyenne pondérée par les degrés de contrôle :** ACS Catal. 9 (2019), « Apparent Activation Energies in Complex Reaction Mechanisms » (résumé lu seulement). À citer au § 3.
- **Coefficients de contrôle du second ordre :** ils existent en analyse du contrôle métabolique (de mémoire, années 1990, non relu). Le théorème B leur est apparenté ; chercher là avant de le dire nouveau.
- Que des étapes en série donnent un Arrhenius concave et des voies parallèles un Arrhenius convexe est un savoir courant ; la note en donne une forme prouvée.
- Quatre recherches web n'ont trouvé ni l'équivalence du théorème A, ni la formule B, ni le critère C. Cela ne prouve pas leur nouveauté.

## 6. Point le plus fragile
Dans la note : le « deux sommets » de l'exemple 5, tant que le lemme d'unicité n'y est pas. Pour la portée : le théorème 3 seul est proche du connu dans le cas linéaire ; la valeur est dans l'équivalence A, la courbure B et le critère C. Dans ces renforcements, la partie la plus délicate est (i) ⇒ (ii), étape (2) ; elle exige « pour toutes les constantes k, k' > 0 » et ne dit rien d'un mécanisme dont certaines étapes sont irréversibles par hypothèse. Elle n'exclut pas non plus que l'état à X_i < 0 soit instable. Les preuves A, B et C n'ont été relues que par leur auteur.
