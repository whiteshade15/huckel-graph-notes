# Troisième relecture : la preuve du théorème 3 (`relecture2/PREUVE.md`)
31 décembre 2026. Relecture faite par une IA, pas par un spécialiste. Texte relu : 118 lignes, sha256 `e87822fd…c266a8`. Les deux autres rapports n'ont été lus qu'après mon avis.

## Verdict
**Le théorème 3 est prouvé après corrections.** Une seule correction est nécessaire : dans 6.5 (4), un pas est affirmé sans preuve (défaut 1). Je donne une preuve courte. Les autres défauts sont des précisions de rédaction. Je n'ai trouvé ni cas oublié, ni comptage faux, ni énoncé final faux.

Le verdict suppose les faits classiques du § 6.1, le théorème de Whitney et le théorème 2 (utilisé en 6.6). Je n'ai pas refait la preuve du théorème 2.

## Défauts, par gravité

### 1. (Moyenne, à corriger) 6.5 (4) : le déroulement de P dans le cône C
**Passage.** « Le déroulement P → C est un homéomorphisme local, y compris en N, et envoie le bord de P bijectivement sur la courbe fermée r = f(θ). »

**Pourquoi.** Le déroulement est défini de proche en proche sur P privé de N. Il ne donne une application vers C que si aucun point de P autre que N ne tombe sur z, la pointe de C. Si un tel point x existait, le déroulement ne serait pas un homéomorphisme local en x, car C n'y est pas plat. Le compte des antécédents par le nombre de tours suppose donc ce qu'il faut montrer. De plus, « parcourue une seule fois quand θ augmente de 300° » est affirmé : la rotation de 60° par période fixe l'angle seulement modulo 360°.

**Correction.** Remplacer la fin du paragraphe, à partir de « En coordonnées polaires autour de N », par :

> Notons d le déroulement, défini sur le revêtement de P privé de N, avec d(N) = z. Faire un tour autour de N revient à une rotation autour de z. Le champ de vecteurs V = d − z est donc bien défini sur P, et continu ; il est nul en N, et aux autres points de P envoyés sur z, s'il y en a. Le produit vectoriel ci-dessus est strictement positif et P est à gauche du bord : V sort donc strictement de P le long de chaque morceau du bord, et des deux côtés de chaque coin. Partons d'un point de P et suivons −V : le déroulé va en ligne droite vers z, et le chemin ne peut pas quitter P. Il tend donc vers un zéro de V. Les points qui tendent vers un zéro donné forment un ouvert. P est connexe et réunion disjointe de ces ouverts : il n'y a qu'un zéro, N. Tout point de P autre que N est donc au bout d'un unique segment droit issu de N et contenu dans P. Il est déterminé par la direction de ce segment en N (300° de directions) et par sa longueur. Comme V sort strictement au bord, chaque direction rencontre le bord exactement une fois. Donc P est isométrique à la région r ≤ f(θ) du cône C, où r = f(θ) est le bord, parcouru une seule fois.

Le nombre de tours devient inutile. Contrôle direct : vus de z, les cinq points d'une période sont dans un même quart de plan (angles de −90° à 0°), donc l'angle augmente bien de 60° par période, et pas de 420° (`b_cone.py`, huit valeurs de L de 0,001 à 1000).

### 2. (Mineure) 6.3, remarque (R) : énoncé trop fort
**Passage.** « Si η ne laisse pas chaque bord de R_0 à sa place, alors r = 1. »

**Pourquoi.** L'argument montre seulement que, si r ≥ 2, η conserve *au moins un* bord. Pour b = 3, η pourrait a priori fixer un bord et échanger les deux autres. Les deux usages restent justes : trois bords qui tournent, ou deux bords échangés.

**Correction.** « Si η ne conserve aucun bord de R_0, alors r = 1. En effet, si r ≥ 2, R_1 est du côté d'un seul bord de R_0 ; η conserve R_0 et R_1, donc ce bord. Pour b = 2, si η échange les deux bords, il n'en conserve aucun. »

### 3. (Mineure) 6.1 et 6.3 : ordre de h
**Passage.** « Soit ω l'ordre de h³ sur un morceau », et aussi « η est une rotation », « puissances non triviales de η ».

**Pourquoi.** L'homéomorphisme h n'a pas d'ordre fini en général. Sur T' non connexe, il n'y a pas non plus une seule rotation : par exemple η^ℓ est l'identité sur K mais pas sur T_0. Tous les usages portent en fait sur l'application combinatoire d'un seul morceau, donc rien n'est faux.

**Correction.** Ajouter à la fin de 6.1 : « Ordre, rotation, réflexion et point fixe s'entendent toujours pour l'automorphisme de carte que h, ou une de ses puissances, induit sur un morceau de T' qu'elle conserve. Cet automorphisme est d'ordre fini, et les faits (c) et (d) s'y appliquent. L'homéomorphisme h lui-même n'est pas supposé d'ordre fini. »

### 4. (Mineure) 6.3 (viii) : « leur cycle est Z* »
**Pourquoi.** Il faut dire pourquoi les liaisons v_i v_{i+1} sont celles de Z*, et pas des diagonales. Pour Z, il faut dire où est tracée la diagonale, car T_0 a un trou.

**Correction.** « Une arête de T_0 entre deux sommets de Z est tracée dans le disque bordé par Z qui contient T_0, R_1 et K*. Si elle n'est pas dans Z, elle croise son image par la rotation d'un cran, car T est simple. De même pour Z*. Donc, si les v_i sont sur Z*, les arêtes v_i v_{i+1} sont celles de Z*. »
Ajouter : « η ne fixe aucun sommet de T_0, car ses deux cellules fixes sont les faces qui contiennent R_0 et R_1 (iv). »

### 5. (Mineure) 6.6, ordre 2 : domaine et noms
**Passage.** « Un atome dont les trois voisins ne sont pas retirés a le même ordre cyclique de voisins dans F et dans F_e. »

**Pourquoi.** C'est vrai seulement avec les bons noms, et pour un atome qui est lui-même dans le domaine. Si S = {x, y}, il faut avoir échangé p et q dans F_e.

**Correction.** « Soit ψ' égal à ψ, ou à ψ après échange de p et q, tel que φ = ψ' hors de S. Par 6.4, ψ' est aussi une involution. Un atome gardé dont les trois voisins sont gardés n'est pas touché par la bascule : si S = {p, q}, ce n'est ni a, ni x, ni b, ni y ; si S = {a, b} ou {x, y}, ce n'est ni p, ni q, et les voisins de p et q encore présents gardent leurs voisins, avec les noms choisis. Son ordre cyclique est donc le même dans F et F_e. »

### 6. (Mineure) Énoncé : ordre sur les faces
« C'est aussi son ordre comme permutation des faces » n'est pas démontré.
**Correction, en fin de 6.4.** « Sur les faces, ψ^{2m} = τ^{2m} = 1. Si ψ^k fixe toutes les faces, alors g_k = g_0. Par (1), k ≥ m + 1, ou k = 0. Un diviseur de 2m plus grand que m est 2m. »

### 7. (Mineure) Deux justifications d'une ligne
- 6.3, b ≥ 3, « il est donc connexe » : ajouter « car R_0 est connexe et ses cordes la coupent en triangles ».
- 6.2, c = 2, « les coins de R_1 forment aussi une orbite » : ajouter « car η commute avec h » ; et, pour l'égalité des bords, « car T est simple ».

## Ce que j'ai attaqué et qui tient
| point | résultat |
|---|---|
| 6.1, (1) et (2), un seul cycle de régions | juste. T_e et T ont bien les mêmes régions : g_0 et g_M sont dans le même quadrilatère |
| 6.2, c = 2 et 3 | juste. Essai de tous les polygones jusqu'à c = 6 : seulement c = 1, et c = 2 avec une rotation d'ordre 5 |
| (3) avec des bords réduits à un sommet | juste, la formule reste la même |
| b ≥ 3, graphe Γ | juste. ℓ = 0 est couvert (M = 3, mais 3ω = 3) |
| b = 2, bords échangés | juste, η renversant ou non l'orientation |
| ℓ1 = 0 | exclu. Plus court : toutes les cordes et g_0 partent du même sommet, qui serait commun à AB et CD |
| (iii), mot de l'anneau | juste. Essai de tous les mots, ℓ1 et ℓ2 de 2 à 9, c ≤ 15 : un seul mot si pgcd = 1, aucun sinon, toujours symétrique |
| (iv), étoile et r ≤ 2 | juste. Deux régions sont bien dans deux faces différentes de T_0 |
| (v), bouts | juste. ℓ = 3 et 4 compris |
| (vii), comptages | juste. Le calcul redonne (6, 11, j = 1, P0 = 5). Sans IPR, il resterait aussi (5, 9) et (5, 8) |
| (viii), demi-tour | juste. Les étiquettes 1 et 2 se correspondent, car K* = h(K) ; la position ne compte pas, car D_a existe pour tout a ; f et D_a respectent tous deux l'orientation |
| 6.4, quart de tour, réflexion, ordre 2m | juste |
| 6.5, signes (6), degrés, D_3 | juste. D_3 échange R_i et R_{6−i} : 2 et 4, 0 et 1 |
| 6.6, ordre 6 | juste : au plus 16 atomes |
| Remarque finale sur IPR | juste |

## Contrôles par calcul (programmes neufs, `carte.py` commun)
- `a_combinatoire.py` : 6.2, (iii) et (vii), résultats ci-dessus.
- `b_cone.py` : valeurs du produit vectoriel, angle par période et symétrie, pour huit L. Puis construction de T' pour m = 5 et L = √3, 2√3, 3√3, 4√3 (110, 260, 470 et 740 atomes). Pour les 32 choix de cordes, il y a toujours au moins une symétrie qui respecte l'orientation, autre que l'identité.
- `c_tubes.py` : tubes de tour 11, 1 à 6 couches, les 11 positions, mot lu dans les deux sens. Le demi-tour existe toujours. Les degrés sont 5 et 6, avec 12 pentagones ; les cages sont IPR à partir de 2 couches.
- `d_etapes.cpp` : tous les fullerènes de 20 à 56 atomes, engendrés par spirale. Pour chaque F sans symétrie et chaque F_e isomorphe à F, il calcule la suite g_k, T', ses morceaux et l'ordre. Résultat : (1) vraie, T' conservé et connexe, orientation renversée, ordre 2. Aucun écart.
- `e_cages.py`, puis `d_etapes.cpp`, sur 128A, 128B, 198A et 198B : T' connexe, M = 3, orientation renversée, ordre 6 sur les faces et sur les atomes, avec les deux façons de nommer p et q.

**Limite.** L'énumération jusqu'à 56 atomes ne contient aucune cage IPR et n'a montré que l'ordre 2. Elle contrôle le cadre, pas les cas 6.3 et 6.5. Ceux-ci sont contrôlés sur les cages symétriques construites exprès.

## Relancer
`python3 a_combinatoire.py`, `python3 b_cone.py`, `python3 c_tubes.py`. `g++ -O2 -o d d_etapes.cpp`, puis `./d N` avec N = nombre de faces (12 à 30). `python3 e_cages.py DOSSIER`, puis `./d 0 DOSSIER/128A.txt`. Sorties dans `out_*.txt`.
