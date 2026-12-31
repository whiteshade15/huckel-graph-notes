# La conjecture des « presque-miroirs » est fausse : un fullerène à 128 atomes
Cyrus White (whiteshade15), 30 décembre 2026.
Statuts : [P] prouvé ici, au besoin par calcul exact ; [C] cité et lu ; [S] supposé, ou source lue en partie ; [G] conjecturé.

> **Réserves.** Nous n'affirmons pas que ce résultat est nouveau. Preuves, programmes et relectures ont été produits avec l'aide d'une IA ; aucun spécialiste ne les a relus. Un dépôt Zenodo de décembre 2026 sur la même conjecture n'a été lu qu'en résumé (§ 2).

## 1. Question
Un fullerène est un graphe cubique plan 3-connexe dont les faces sont des pentagones et des hexagones. On l'appelle aussi *cage* ; les atomes sont les sommets et les liaisons les arêtes. Il est « IPR » si deux pentagones ne se touchent jamais. Un *automorphisme partiel* de F est un isomorphisme φ entre deux sous-graphes induits F − S et F − S', avec |S| = |S'| = k, sa *déficience*. La *profondeur* d(F) est la plus petite déficience d'un automorphisme partiel autre qu'une restriction de l'identité.

φ est un *presque-miroir* (définition 3 de Pastorek) si φ(φ(x)) = x chaque fois que x et φ(x) sont dans son domaine, et s'il renverse l'ordre cyclique des voisins de tout atome dont les trois voisins sont dans le domaine.

**Conjecture 1 de Pastorek** ([arXiv:2609.02585](https://arxiv.org/abs/2609.02585), section 7) [C]. Si F est un fullerène IPR sans symétrie avec d(F) ∈ {2, 3}, alors d(F) est réalisée par un presque-miroir. L'auteur l'a vérifiée sur les 727 cages concernées, jusqu'à 118 atomes.

## 2. État de l'art
- [C] Pastorek, arXiv:2609.02585 : la conjecture, ses vérifications, et d(F) ∈ {0, 2, 3, 4}.
- [C, PDF lu, archive non lue] H. C. Jung, Zenodo 24980896 (version du 9 décembre 2026 de 24714172) : dans 43 cages, les 39 automorphismes partiels de déficience 2 retirent la même paire des deux côtés et sont des involutions qui renversent l'orientation. La section 5 demande si une application entre deux paires différentes peut renverser l'orientation sans être involutive, et si toute cage de profondeur 2 a exactement trois paires retirées donnant des presque-miroirs. Les cages du théorème 1 répondent oui à la première question et non à la seconde.
- [S, résumé seul] Zenodo 24778735 (3 décembre 2026) : coupes après suppression de trois atomes ; dit que la conjecture reste ouverte en général.
- [S, résumé automatique] arXiv:2612.05515, coécrit par l'auteur de la conjecture, sur la profondeur des graphes en général : ne semble pas parler de fullerènes.
- Cherché le 30/12/2026, sans trouver de réfutation : OpenAlex (5 formulations), recherche web étendue (2), tickets GitHub (4) et dépôts GitHub (3).

## 3. Résultats
**Théorème 1 [P, par calcul exact].** La conjecture 1 est fausse. Il existe un fullerène IPR à 128 atomes, sans symétrie, avec d(F) = 2, dont aucun automorphisme partiel de déficience 2 n'est un presque-miroir. Il a exactement six automorphismes partiels non triviaux de déficience 2. Tous sont des restrictions de φ ou φ⁻¹ pour une même permutation φ d'ordre 6 des atomes, sauf que deux des six ne coïncident avec φ ou φ⁻¹ qu'à l'échange près des images de deux atomes voisins (l'échange de p et q du théorème 2). Quatre exemples sont donnés : deux à 128 atomes et deux à 198 atomes.

**Bascule.** Soit e = pq une liaison d'un fullerène, a et x les autres voisins de p, b et y ceux de q, dans l'ordre cyclique a, x, b, y autour de e. La *bascule* de e (transformation de Stone-Wales) relie p à x et b, et q à y et a. On note F_e le graphe obtenu.

**Théorème 2 [P].** Soit F un fullerène sans symétrie, IPR ou non. Alors d(F) = 2 si et seulement si F_e est isomorphe à F pour une liaison e. De plus, tout automorphisme partiel non trivial de déficience 2 est la restriction d'un isomorphisme ψ : F_e → F, à l'échange près des noms p et q dans F_e, et les atomes retirés sont {p, q}, {a, b} ou {x, y}.

Les *faces de côté* d'une liaison sont les deux faces qui la contiennent ; ses *faces de bout* sont les deux autres faces qui contiennent l'un de ses bouts. Une liaison est *basculable* si ses deux faces de côté sont des hexagones et ses deux faces de bout des pentagones. C'est nécessaire pour que F_e soit un fullerène.

**Théorème 3 [P].** Soit F un fullerène IPR sans symétrie avec d(F) = 2. Alors chaque ψ du théorème 2 renverse l'orientation et son ordre est 2 ou 6. Il donne un presque-miroir si et seulement si son ordre est 2.

**Lecture.** L'ordre 6 correspond à une cage qui aurait un axe d'ordre 3 et un plan miroir perpendiculaire. Trois liaisons basculables coupent ce plan. Deux sont dans un sens et la troisième dans l'autre : aucune symétrie ne reste, mais tourner d'un tiers de tour en passant par le miroir ne change qu'une liaison. Le théorème s'applique aux quatre cages. Pour la profondeur 2, il dit que c'est la seule façon d'échapper à la conjecture. La conjecture confond donc « symétrie cachée » et « miroir caché » : la symétrie cachée peut être une rotation-réflexion.

**Non résolu.** Le cas d(F) = 3. Le théorème 3 pour les fullerènes qui ne sont pas IPR (voir la remarque à la fin du § 6). Le plus petit contre-exemple : il a entre 120 et 128 atomes, d'après la vérification de Pastorek pour la borne basse. [G] Il existe des contre-exemples de taille arbitrairement grande.

## 4. Preuve du théorème 1
`scripts/verif.py` (bibliothèque standard seulement) lit la liste des voisins et la liste des faces, puis vérifie :
1. le graphe est cubique, 3-connexe (toutes les suppressions de 1 ou 2 atomes), et les faces en font une sphère à 12 pentagones deux à deux sans atome commun, les autres faces étant des hexagones ;
2. le seul automorphisme du graphe abstrait est l'identité ;
3. aucun automorphisme partiel non trivial de déficience 1 ;
4. tous les isomorphismes F − S → F − S', pour toutes les paires S et S', par retour en arrière exhaustif sur le graphe abstrait, sans se servir du plan ni du théorème 2. Des couleurs de voisinage servent seulement à écarter les paires impossibles. Il en reste six non triviaux ;
5. pour chacun, φ(φ(x)) ≠ x pour 122 atomes (cages à 128 atomes), alors que l'ordre cyclique est renversé partout. ∎

**Contrôle par Lean.** Le cœur du théorème 1 est vérifié en Lean, pas la réfutation entière. Le fichier `lean/NearMirror.lean` fait vérifier par le noyau de Lean 4, pour la première cage à 128 atomes, sans bibliothèque ajoutée, sans `sorry`, sans `native_decide` :
- la seule symétrie du graphe abstrait est l'identité ;
- il existe un automorphisme partiel non trivial après suppression de deux atomes ;
- aucun presque-miroir n'existe après suppression d'un ou deux atomes ;
- les faces suivies autour des atomes ont 5 ou 6 côtés, chaque atome est sur au plus un pentagone, et 60 atomes sont sur un pentagone.

Lean ne vérifie pas la connexité ni la 3-connexité, ni le passage de ces faces à la planarité (formule d'Euler, 128 − 192 + 66 = 2), ni l'absence d'automorphisme partiel non trivial de déficience 1 (contrôlée par `verif.py`, et exclue par le théorème 4 de Pastorek). Il ne vérifie ni les trois autres cages, ni les théorèmes 2 et 3. Les seuls axiomes utilisés sont `propext` et `Quot.sound`, qui font partie de Lean.

## 5. Preuve du théorème 2
On utilise : F est de maille 5 ; il est cycliquement 5-arête-connexe (toute coupe dont les deux côtés contiennent un cycle a au moins 5 arêtes) ; deux faces distinctes ont en commun rien ou une arête, donc deux atomes non voisins sont ensemble dans au plus une face (*). Ces trois faits sont énoncés par Pastorek (section 5 et observation 4) [C].

**Sens facile.** Si ψ : F_e → F est un isomorphisme, alors F_e − {p, q} = F − {p, q}, donc ψ s'y restreint en un automorphisme partiel de déficience 2. S'il était trivial, ψ fixerait tous les atomes sauf p et q. Alors F et F_e auraient les mêmes liaisons à l'échange de p et q près, ce qui est faux car {a, x} n'est ni {x, b} ni {a, y}. Donc d(F) ≤ 2, et d(F) ≥ 2 d'après Pastorek (théorème 4) [C].

**Sens difficile.** Soit φ : F − S → F − S' non trivial, |S| = 2, G = F − S. On construit F' en ajoutant à G deux atomes reliés entre eux et à G comme S' l'est à F − S', à travers φ. Alors φ se prolonge en un isomorphisme ψ : F' → F, et F' est un fullerène. Si F' = F (à l'échange près des deux atomes ajoutés), ψ est un automorphisme non trivial de F, exclu. Donc F' ≠ F.

*Le plongement de G est unique.* Soit Ĝ le graphe cubique obtenu en enlevant de G un éventuel atome de degré 1, puis en effaçant les atomes de degré 2. C'est possible : G n'a pas de cycle formé seulement d'atomes de degré 2. Ces atomes sont voisins d'un atome retiré ; deux voisins du même atome retiré ne sont pas liés (maille 5), donc un tel cycle alternerait entre voisins du premier et voisins du second. Il contiendrait à la suite un voisin du premier, un voisin du second et un autre voisin du premier ; avec le premier atome retiré, cela fait un cycle de longueur 4, impossible. Si on a enlevé un atome c de degré 1, son voisin z devient aussi de degré 2, mais z n'est voisin d'aucun autre atome de degré 2 (cela ferait un cycle de longueur 4 passant par c), donc l'argument tient. Si Ĝ avait une coupe d'au plus deux arêtes, chaque côté contiendrait un cycle : un côté à w sommets avec au plus deux arêtes sortantes a au moins (3w − 2)/2 arêtes internes, donc au moins w si w ≥ 2 ; et si w = 1, la parité impose une boucle. On la relève en une coupe de G d'au plus deux arêtes, puis on replace les atomes de S. S'ils ne sont pas voisins, chacun va du côté où il a le plus de voisins, et ajoute au plus une arête. S'ils sont voisins, on les met ensemble du côté où se trouvent au moins deux de leurs quatre autres voisins, ce qui ajoute au plus deux arêtes. La coupe de F a au plus quatre arêtes, avec un cycle de chaque côté : impossible. Donc Ĝ est 3-arête-connexe et cubique, donc simple et 3-connexe, et son plongement est unique à réflexion près (Whitney). Celui de G l'est aussi, sauf la place de l'atome de degré 1.

Le type de S' est celui de S (nombre d'arêtes et degrés de G).

*Cas I : S = {p, q}, voisins.* Les quatre voisins a, x, b, y sont distincts (maille 5) et bordent dans cet ordre une face T de G, le trou. Dans F', les deux atomes ajoutés sont voisins, donc dans une même face de G qui contient a, x, b, y. C'est T : une autre face de G est une face de F, et contiendrait a et x, déjà ensemble dans une face passant par p, contre (*). Dans T, deux paires reliées ne se croisent pas : la partition est {a, x | b, y}, qui redonne F, ou {x, b | y, a}, qui donne F_e.

*Cas II : S = {a, b}, non voisins et sans voisin commun.* Notons a1, a2, a3 et b1, b2, b3 leurs voisins, u et v les atomes ajoutés. Comme F' ≠ F, on peut supposer u relié à a1, a2 et b1, et v à a3, b2 et b3. Par (*), u est dans une face de G qui n'est pas une face de F et contient a1 et a2.

- *II.1 : a et b n'ont pas de face commune.* Les trous T_a et T_b sont distincts. Montrons que u est dans T_a (de même, v est dans T_b). Sinon u est dans T_b, donc a1 et a2 sont sur des faces R1 et R2 de F qui contiennent b. Soit Q la face qui contient a1, a et a2. Si R1 = R2, cette face et Q contredisent (*). Sinon R1, R2 et Q se touchent deux à deux, donc ont un atome commun w (Pastorek, observation 4(b)). L'atome b n'est pas sur Q, donc w est l'autre bout de la liaison commune à R1 et R2. De plus Q et R1 ont en commun une liaison, qui contient a1 et w ; Q et R2 ont en commun une liaison, qui contient a2 et w. (On a w ≠ a1 et w ≠ a2 : sinon a1 et a2 seraient sur une même face R1 ou R2, exclu ci-dessus.) Alors a, a1, w, a2 est un cycle de longueur 4, impossible.
 Donc u est dans T_a et v dans T_b. Le bord de T_a est formé de trois arcs, entre a1 et a2, a2 et a3, a3 et a1, de longueur 3 ou 4 (la face moins deux). L'atome b1 est sur l'un d'eux. S'il est entre a1 et a2, il coupe un arc de longueur au plus 4 en deux morceaux ; l'un a une longueur au plus 2, et ferme avec u un cycle de longueur au plus 4, impossible. S'il est entre a2 et a3 (l'autre cas est symétrique), l'arc de a2 à b1 a une longueur au moins 3, donc exactement 3, et b1 est voisin de a3. Posons p = a3 et q = b1. Alors F' s'obtient de F en remplaçant les liaisons ap et bq par bp et aq. Comme a et b n'ont pas de face commune, ils sont opposés dans l'ordre cyclique a, x, b, y autour de pq : F' est la bascule de pq, et S = {a, b}.
- *II.2 : a et b ont une face commune R.* Elle est unique par (*). N'ayant ni liaison ni voisin commun, a et b sont opposés dans un hexagone. On renumérote leurs voisins pour que R = a, a2, b2, b, b3, a3. Il y a un seul trou, dont les six atomes sont dans l'ordre a1, a2, b2, b1, b3, a3. Les atomes u et v y sont tous deux, sans croisement : chacun est relié à trois atomes consécutifs. Outre F, il reste {a1, a2, b2} et {a2, b2, b1} avec leurs compléments. Tous deux contiennent a2 et b2, qui sont voisins, ce qui donne un triangle : impossible.

*Cas III : S = {a, b} avec un voisin commun c.* Il est unique (maille 5). Soit z son troisième voisin, a1, a2 et b1, b2 les autres voisins de a et b. Dans G, c est de degré 1 ; dans F', il est donc relié à u et v. Les atomes c, u, v sont ensemble dans une face de G − c qui contient z, a1, a2, b1, b2. C'est le trou de {a, b, c}, par (*) avec a1 et a2. Il porte ces atomes dans l'ordre z, a1, a2, b2, b1. L'arbre formé de c, u, v est dessiné sans croisement dans ce trou, donc les deux atomes reliés à u sont consécutifs dans cet ordre, z mis de côté comme extrémité, et ceux reliés à v aussi : seule la partition {a1, a2 | b2, b1} convient, car les deux autres contiennent a1 avec b1 ou b2, et ces paires ne sont pas consécutives. Donc F' = F, exclu.

Dans tous les cas F' = F_e, et S est {p, q}, {a, b} ou, en échangeant les rôles, {x, y}. ∎

## 6. Preuve du théorème 3
Rappel : F est IPR et sans symétrie, et ψ : F_e → F est un isomorphisme. L'ordre est celui de ψ comme permutation des atomes ; c'est aussi son ordre comme permutation des faces.

**Plan.** On passe au dual (6.1). On retire les arêtes que ψ déplace en suite ; ce qui reste, T', est conservé par ψ. On montre que T' est connexe (6.3), donc que ψ se comporte comme une symétrie ordinaire de T', d'ordre 2m avec m = 1, 3 ou 5 (6.4). Puis on exclut m = 5 (6.5).

### 6.1 Cadre

**Faits utilisés.** (a) Le dual T de F est une triangulation *simple* de la sphère (deux faces de F ont au plus une liaison commune). Ses sommets sont les faces de F, leurs degrés sont 5 ou 6, avec douze sommets de degré 5 ; ses triangles sont les atomes. IPR veut dire : deux sommets de degré 5 ne sont pas voisins ; alors F a au moins 60 atomes, donc T a au moins 32 sommets. (b) Whitney : un isomorphisme entre graphes plans 3-connexes respecte les faces. (c) Un automorphisme d'une carte connexe de la sphère (graphe plan connexe) qui respecte l'orientation et fixe un brin est l'identité ; un automorphisme qui respecte l'orientation et n'est pas l'identité fixe exactement deux cellules (sommets, arêtes ou faces), et ses puissances non triviales fixent les mêmes. On dira « rotation ». (d) Un automorphisme qui renverse l'orientation, de carré 1, et qui fixe un point, est une réflexion : ses points fixes forment un cercle.

**Bascule.** Soit AB l'arête de T duale de e, et ABC, ABD ses deux triangles. A, B, C, D sont distincts. La bascule remplace AB par CD et donne T_e, dual de F_e. Comme F_e est un fullerène, T_e est simple, donc CD n'est pas une arête de T. Les degrés étant 5 ou 6 avant et après, A et B sont de degré 6 dans T, C et D de degré 5. Par (b), ψ donne un isomorphisme de cartes T_e → T, réalisé par un homéomorphisme h de la sphère. T_e et T ont les mêmes sommets.

**Suite des cordes.** Posons g_0 = CD et g_k = ψ^k(g_0). Une arête de T autre que AB est aussi une arête de T_e, donc son image est une arête de T. Les g_k avec k ≥ 1 restent donc des arêtes de T tant qu'on n'a pas rencontré AB. On rencontre AB : sinon la suite se répéterait, g_i = g_j avec 1 ≤ i < j, et g_0 = g_{j−i} serait une arête de T. Soit M ≥ 1 le premier indice avec g_M = AB. Les paires g_0, …, g_M sont toutes différentes. (1)

Posons T' = T − {g_1, …, g_M} = T_e − {g_0, …, g_{M−1}}. Donc h conserve T'. On appelle *cordes* les arêtes g_1, …, g_M de T, et *régions* les faces de T' qui contiennent des cordes. Toutes les autres faces de T' sont des triangles.

**Les régions.** Les arêtes CD et AB sont dans la même région, R_0. Comme h envoie g_k sur g_{k+1}, il permute les régions en un seul cycle R_0 → R_1 → … → R_{r−1} → R_0, et chacune contient c = M/r cordes. Posons η = h^r. Il conserve chaque région. Dans R_0, il envoie g_0 → g_r → g_{2r} → … → g_{cr} = AB. Les cordes de R_0 dans T_e sont tous les termes de cette suite sauf le dernier, celles de T tous les termes sauf le premier. (2)

T' n'est pas supposé connexe. Un bord de région peut a priori repasser par un même sommet : on parle donc de *coins* (positions sur le bord), et non de sommets.

**Convention.** Ordre, rotation, réflexion et point fixe s'entendent toujours pour l'automorphisme de carte que h, ou une de ses puissances, induit sur un morceau (une composante connexe) de T' qu'elle conserve. Cet automorphisme est d'ordre fini, et les faits (c) et (d) s'y appliquent. L'homéomorphisme h lui-même n'est pas supposé d'ordre fini.

### 6.2 Si R_0 est un disque, elle a une seule corde

R_0 est un polygone à c + 3 coins, triangulé par ses c cordes, et η agit sur ces coins par une rotation ou une réflexion du polygone. Par (2), toutes les cordes de R_0, dans T comme dans T_e, coupent le bord en morceaux de mêmes longueurs. Si c ≥ 2, une triangulation de polygone a une corde qui détache un seul coin (longueur 2) ; donc toutes les cordes font de même. Deux cordes qui ne se croisent pas détachent deux coins non voisins, donc 2c ≤ c + 3 et c ≤ 3.

- **c = 3.** Les trois cordes forment un triangle dans un hexagone. En basculer une donne une corde de longueur 3 : exclu.
- **c = 2.** R_0 est un pentagone et ses deux cordes partent d'un même coin. Les cinq diagonales du pentagone forment un cycle, où deux diagonales voisines sont celles qui ne se croisent pas ; g_0, g_r, g_{2r} y sont consécutives et η avance d'un cran, donc η est une rotation d'ordre 5 du pentagone. Si deux coins étaient un même sommet, les cinq le seraient (5 est premier) et T aurait une boucle. Les cinq coins sont donc cinq sommets, de même degré d dans T'. Les cordes de R_0 leur ajoutent 2, 1, 1, 0, 0.
  - Si aucune autre région ne touche ces sommets, deux degrés de T diffèrent de 2 : impossible avec 5 et 6.
  - Sinon r ≥ 2. T' est connexe, car toutes les régions sont des disques, images de R_0. η est une rotation de T' qui fixe toutes les régions : r = 2, par (c). Les coins de R_1 = h(R_0) forment aussi une orbite de η, car η commute avec h. Ils ne sont pas disjoints de ceux de R_0 : ce sont les mêmes. Le bord de R_1 est alors un pentagone conservé par η sur les mêmes cinq sommets, sans croisement et hors de R_0 : une diagonale croiserait son image par η, donc c'est le bord de R_0, car T est simple. T aurait 5 sommets : impossible.

Donc c = 1. R_0 est le quadrilatère ACBD.

### 6.3 R_0 est un disque

Supposons le contraire. Le bord de R_0 a b ≥ 2 composantes, et chacune appartient à une composante connexe différente de T' (un *morceau*). Une telle composante, appelée aussi *bord*, peut être un sommet isolé (longueur 0). Si L est la somme des longueurs, compter les côtés des triangles de R_0 et la caractéristique d'Euler 2 − b donne

 c = L + 3b − 6. (3)

**Chaque corde joint deux bords différents, g_0 aussi.** Si une corde a ses deux bouts sur le même bord, elle sépare R_0. Comme η passe de l'une à l'autre par (2), toutes la sépareraient ; aucune corde ne relierait deux bords, et R_0 coupée par ses cordes ne serait pas faite de triangles. (4)

**Remarque (R).** Si η ne conserve aucun bord de R_0, alors r = 1. En effet, si r ≥ 2, R_1 est du côté d'un seul bord de R_0 ; η conserve R_0 et R_1, donc ce bord. Pour b = 2, si η échange les deux bords, il n'en conserve aucun.

**Cas b ≥ 3.** Le dual de R_0 (un point par triangle, un lien par corde) est connexe, aucun de ses liens ne le coupe en deux par (4), et il a b − 1 ≥ 2 cycles indépendants. Un de ses points a donc trois liens : un triangle a trois cordes pour côtés, et par (4) trois bords sont joints deux à deux. Soit Γ le graphe dont les points sont les bords et dont les liens sont les images par les puissances de η de la paire de bords joints par g_0. Il contient toutes les paires de bords jointes par une corde ; il est donc connexe (R_0 est connexe et ses cordes la coupent en triangles) et contient un triangle. Un groupe cyclique y agit avec une seule orbite de liens. S'il y avait deux orbites de points, Γ serait biparti, sans triangle. Donc η fait tourner les b bords, les liens joignent i à i + s modulo b avec s premier à b, et un triangle impose 3s ≡ 0. Donc b = 3 et η fait tourner les trois bords. Par (R), r = 1 ; T' a trois morceaux, images les uns des autres, de même longueur de bord ℓ. Par (3), M = c = 3ℓ + 3. Soit ω l'ordre de h³ sur un morceau ; c'est le même pour les trois, donc ψ^{3ω} fixe tous les sommets, et (1) donne M + 1 ≤ 3ω, donc ω ≥ ℓ + 2. Or h³ conserve le bord du morceau : si ℓ = 0, ω = 1 ; sinon ω divise ℓ (rotation) ou 2 (réflexion). Impossible.

**Cas b = 2, η échange les deux bords.** Par (R), r = 1. Les deux morceaux ont le même ℓ, et M = c = 2ℓ, donc ℓ ≥ 1. Comme ci-dessus, avec ω l'ordre de h² sur un morceau, 2ℓ + 1 ≤ 2ω, donc ω ≥ ℓ + 1. Mais h² respecte l'orientation : ω divise ℓ. Impossible.

**Cas b = 2, η garde chaque bord.** Notons ℓ1 et ℓ2 les longueurs ; c = ℓ1 + ℓ2.

*(i) η respecte l'orientation, et ℓ1, ℓ2 ≥ 2.* Si η renverse l'orientation, il agit sur chaque bord par une réflexion ou fixe le sommet isolé ; donc η²(g_0) = g_0 et (1) donne c ≤ 1. Mais T est simple, donc une longueur vaut 0 ou au moins 2, et c ≥ 1 : impossible. Si ℓ1 = 0, le bord 1 est un sommet et toutes les cordes en partent, donc c'est A ou B, disons A ; alors C et D, voisins de B sur le bord 2, sont sur le même bord, contre (4).

*(ii) Les bords.* Un triangle de R_0 a exactement un côté sur le bord et deux cordes : avec une seule corde, celle-ci séparerait R_0, contre (4) ; trois cordes demanderaient trois bords. Tout coin reçoit donc au moins une corde de T (sinon ses deux côtés de bord seraient dans un même triangle). Par (2), les bouts des cordes sur un bord donné sont dans une seule orbite de η. Donc η fait tourner les coins du bord i, transitivement, avec l'ordre ℓ_i. Dans le contour d'un graphe plan connexe non réduit à un point, un sommet au moins n'apparaît qu'une fois ; tous alors. Le bord est donc un cycle simple, ou une seule arête parcourue dans les deux sens (ℓ_i = 2).

*(iii) Le mot de l'anneau.* Les c triangles forment un anneau. Notons 1 ou 2 le bord qui porte le côté de chacun : c'est un mot circulaire w, avec ℓ1 lettres 1 et ℓ2 lettres 2. Numérotons les cordes de T de 0 à c − 1 autour de l'anneau, AB en 0, et w_i la lettre entre les cordes i et i + 1. Comme CD joint les deux bords, la bascule échange les lettres différentes w_{−1} et w_0 et ne change rien d'autre. η avance de s positions. Il va de la position 0 (g_0) à la position 0 (AB) en passant une fois par toutes les autres, donc s est premier à c. De plus w_{i+s} = w_i sauf si i = −1 ou 0, et w_s = w_{−1}, w_{s−1} = w_0. En suivant s, 2s, 3s, …, cs = 0, la lettre reste donc w_{−1} jusqu'à la position −1, puis w_0 jusqu'à la fin. Ainsi les positions d'une lettre forment une progression s, 2s, …, ks = −1. Donc s·ℓ1 ≡ ±1 (mod c), et **pgcd(ℓ1, ℓ2) = 1**. Comme s est fixé au signe près par ℓ1, et que −s donne la même progression lue à l'envers, w est unique à rotation près. L'application i → s − 1 − i conserve la progression : **w est égal à son image dans un miroir**. (5)

*(iv) Une chaîne d'au plus trois morceaux.* Relions chaque morceau aux régions qu'il touche : sur la sphère, on obtient un arbre où chaque région a deux voisins. C'est donc un arbre dont les points sont les morceaux et les liens les régions. h agit dessus transitivement sur les liens : chaque lien touche une feuille, donc c'est une étoile. Si r ≥ 3, soit T_0 le morceau central ; η y agit par une rotation non triviale (d'ordre ≥ 2 sur le bord tourné vers R_0) et fixe les r faces de T_0 qui contiennent les régions : contre (c). Donc r ≤ 2. Toute région a au moins un *bout*, morceau qui est une feuille ; prenons-le comme bord 1 de R_0, avec ℓ = ℓ1.

*(v) Les bouts.* Soit K un bout. Si ℓ = 2, K est une arête. Sinon K est un disque triangulé, bordé par un cycle simple u_1, …, u_ℓ, et η en est une rotation transitive sur le bord. Tous les u_i ont donc le même degré δ dans K, et les puissances non triviales de η ne fixent qu'une cellule de K, son centre. Le bord reçoit c > ℓ bouts de cordes, au moins un par sommet, donc au moins deux pour l'un d'eux : δ ≤ 4.
 - δ = 2 : K est un triangle, ℓ = 3.
 - δ = 3 : les triangles posés sur les arêtes du bord ont tous le même sommet ; K est une roue, de centre de degré ℓ, donc ℓ = 5 ou 6.
 - δ = 4 est impossible. Soit v_i le troisième sommet du triangle posé sur u_i u_{i+1} ; u_i est relié à v_{i−1} et v_i, différents et voisins. Les v_i ne sont pas sur le bord (une diagonale du bord croiserait son image par rotation) et ne sont pas tous égaux, donc aucun n'est le centre : ils sont ℓ sommets distincts, d'une même orbite, et forment un cycle simple qui borde un disque plus petit, où leur degré δ' vaut leur degré dans T moins 2, soit 3 ou 4. Si δ' = 3, les v_i sont tous de degré 5 et voisins : contre IPR. Si δ' = 4, on recommence dans le disque plus petit. Cela ne peut pas durer toujours.

 Donc K est une arête, un triangle, ou un sommet de degré ℓ = 5 ou 6 entouré de ses voisins.

*(vi) r = 1 est impossible* : T aurait deux bouts pour seuls morceaux, donc au plus 14 sommets.

*(vii) r = 2.* Les morceaux sont K, T_0 et K* = h(K) ; h échange R_0 et R_1 et conserve T_0. Notons ℓ0 la longueur des deux bords Z et Z* de T_0. Dans T, chaque bord de R_0 contient un sommet de degré 6 (A ou B) et un de degré 5 (C ou D), par (4). Donc si ℓ = 5, le centre de K, de degré 5, a un voisin de degré 5 : contre IPR. Comptons les bouts de cordes sur le bord de K, qui sont ℓ + ℓ0, en notant j le nombre de sommets de degré 5 sur ce bord :
 - arête : j = 1, 4 + 5 = 2 + ℓ0, donc ℓ0 = 7 ;
 - triangle : j = 1, 3 + 4 + 4 = 3 + ℓ0, donc ℓ0 = 8 ;
 - roue à 6 rayons : 1 ≤ j ≤ 3 et 18 − j = 6 + ℓ0, donc ℓ0 = 12 − j.

 Si Z et Z* ont un sommet commun, ils ont les mêmes sommets, car ce sont des orbites de η. Une arête de Z* qui n'est pas dans Z serait une diagonale de Z et croiserait son image par η ; donc Z* = Z = T_0, et T a au plus 7 + 11 + 7 sommets : impossible. Donc Z et Z* sont disjoints. Les sommets de Z ont tous le même degré δ0 dans T_0. Soit P0 le nombre de ceux qui sont de degré 5 dans T. Compter les cordes donne ℓ + ℓ0 = ℓ0(6 − δ0) − P0, et IPR donne P0 ≤ ℓ0/2. Comme 0 < ℓ < ℓ0, on obtient 0 < ℓ0(5 − δ0) < 3ℓ0/2, donc δ0 = 4, P0 = ℓ0 − ℓ et ℓ0 ≤ 2ℓ. Cela exclut l'arête (7 > 4) et le triangle (8 > 6). Pour la roue, pgcd(6, 12 − j) = 1 impose j = 1 : **ℓ = 6, ℓ0 = 11, P0 = 5**.

*(viii) Le tube et le demi-tour.* Du côté de K, on a compté 1 + 5 = 6 sommets de degré 5 ; de même du côté de K*. Tous les autres sommets sont de degré 6. Épluchons T_0 à partir de Z comme en (v) : degré 4 sur le bord, rotation d'ordre 11 qui ne fixe aucun sommet de T_0, car ses deux cellules fixes sont les faces qui contiennent R_0 et R_1 (iv). Une arête de T_0 entre deux sommets de Z est tracée dans le disque bordé par Z qui contient T_0, R_1 et K*. Si elle n'est pas dans Z, elle croise son image par la rotation d'un cran, car T est simple. De même pour Z*. Dès qu'un v_i est sur Z*, tous y sont, et les arêtes v_i v_{i+1} sont alors celles de Z*. Sinon ils sont de degré 6 et on continue. Donc on trouve des cycles successifs de 11 sommets, de degré 6, jusqu'à Z*. Donc T_0 est un tube droit : ses sommets sont (t, i), 0 ≤ t ≤ k, i modulo 11, et (t, i) est voisin de (t, i ± 1), (t + 1, i) et (t + 1, i + 1). Pour tout a modulo 11, D_a : (t, i) → (k − t, a − i) est un automorphisme de T_0, de carré 1, qui respecte l'orientation et échange Z et Z*.
 Soit Δ la réunion de K et de R_0 triangulée comme dans T, et Δ* celle de K* et R_1. Le mot de R_0 et celui de R_1 sont donnés par (5) : ils sont égaux, à rotation près, dans les deux sens de lecture (la bascule ne change ce mot que par une rotation). Les roues ont toutes les symétries de l'hexagone. Il existe donc un isomorphisme f : Δ → Δ* qui respecte l'orientation. Il envoie Z sur Z* comme un certain D_a. L'application égale à f sur Δ, à D_a sur T_0 et à f⁻¹ sur Δ* est cohérente, car D_a est de carré 1. C'est un automorphisme de T autre que l'identité, donc une symétrie de F : exclu. ∎

### 6.4 Orientation et ordre

Toutes les régions sont donc des disques : T' est connexe, c = 1, r = M ; notons m ce nombre. Chaque R_j est un quadrilatère formé des deux triangles qui bordent une corde. Ces deux triangles sont les atomes de V_j = ψ^j({p, q}), car h envoie les triangles de T_e sur ceux de T. **Les paires V_0, …, V_{m−1} sont donc disjointes, et V_m = V_0.**

Soit τ l'automorphisme de la carte T' donné par ψ, et μ = τ^m. Il conserve chaque R_j et y agit de la même façon à un changement de nom près (conjugaison par τ^j). Dans R_0 il envoie CD sur AB, donc il échange les deux diagonales. Ce n'est pas un quart de tour : μ² serait un demi-tour dans chaque R_j, conserverait donc toutes les cordes de T, et serait une symétrie de F non triviale. Donc μ est la réflexion du quadrilatère par rapport à la droite qui joint les milieux de deux côtés opposés. Ainsi μ renverse l'orientation et μ² = 1. Donc τ = ψ **renverse l'orientation et m est impair**. L'ordre de τ divise 2m, ne divise pas m, et est un multiple de m (cycle des R_j) : c'est 2m.

Si m ≥ 3, ρ = τ² est une rotation de T' d'ordre m. Elle fixe exactement deux cellules. Ce ne sont pas des arêtes (m est impair) ni des R_j (elle les permute en un seul cycle). Ce sont donc des triangles, et alors m = 3, ou des sommets dont le degré dans T' est un multiple de m, et ce degré est entre 1 et 6. Donc **m ∈ {1, 3, 5}**.

**Sur les atomes, l'ordre de ψ est aussi 2m.** Hors des V_j, un atome est un triangle de T' et ψ y agit comme τ ; et ψ^m conserve chaque paire V_j, donc ψ^{2m} en fixe les deux atomes. Donc ψ^{2m} = 1. Si ψ^k = 1, les V_j imposent que m divise k. Reste à voir que ψ^m ≠ 1. Sinon μ conserverait chaque triangle de T'. Un tel triangle aurait un sommet x fixé par μ, les deux autres étant échangés ; x n'est pas un coin d'un R_j (μ déplace tous ces coins), donc au moins cinq triangles de T' entourent x, tous conservés ; or une réflexion en conserve au plus deux. T' n'aurait donc aucun triangle et F aurait 2m ≤ 10 atomes : impossible. Tout cela reste vrai si l'on échange les noms p et q dans F_e.

**Sur les faces,** ψ^{2m} = τ^{2m} = 1. Si ψ^k fixe toutes les faces, alors g_k = g_0 ; par (1), k ≥ m + 1 ou k = 0. Un diviseur de 2m plus grand que m est 2m.

### 6.5 m = 5 est impossible

Supposons m = 5. Donnons à chaque triangle de T' des côtés de longueur 1, et à chaque R_j la forme d'un carré de côté 1 : τ devient une isométrie. ρ fixe deux sommets N et S, de degré 5 dans T'. τ les échange : sinon τ, qui renverse l'orientation, agirait sur les cinq arêtes de N par une réflexion, et τ² = 1. Donc μ = τ⁵ les échange aussi. μ est une réflexion, dont le cercle E coupe chacun des cinq R_j selon le segment qui joint les milieux de deux côtés opposés, et sépare la sphère en deux moitiés, l'une contenant N et l'autre S.

Orientons E. Notons NO_j, NE_j les coins de R_j du côté de N, dans ce sens, et SO_j = μ(NO_j), SE_j = μ(NE_j). (O pour ouest.) La corde de R_j dans T est NO–SE (signe +) ou NE–SO (signe −). Comme τ = μρ⁻², τ garde le sens de E et échange nord et sud : il échange + et −. Dans T_e, seul le signe de R_0 est changé. Puisque ψ envoie T_e sur T, les signes de R_0, R_1, R_2, R_3, R_4 dans T sont a, a, −a, a, −a. (6)

**1. N n'est pas un coin.** Sinon, par ρ, il est le même coin (NO ou NE) des cinq R_j, et (6) lui donne 2 ou 3 cordes : degré 7 ou plus. Donc N et S n'ont pas de corde et sont de degré 5 dans T.

**2. Les dix sommets NO_j, NE_j sont distincts.** Les NO_j sont une orbite de ρ de cinq sommets, les NE_j aussi. Si ces orbites coïncident, NO_j = NE_{j+k} pour un k fixe, non nul modulo 5 (les indices suivant l'ordre des R_j sur E). Ce sommet reçoit une corde si R_j est + et une si R_{j+k} est −. Les signes n'étant pas constants et 5 étant premier, l'un de ces sommets en reçoit deux et un autre aucune. Ils ont le même degré dans T' : impossible avec 5 et 6.

**3. Les degrés.** Dans l'orbite des NO_j, tous ont le même degré dans T' et certains ont une corde, d'autres non. Donc ce degré est 5 ; de même pour les NE_j, et au sud. Chaque R_j a deux coins sans corde, de degré 5 dans T : cela fait 10 pentagones, plus N et S, donc 12. **Tous les autres sommets sont de degré 6**, et n'ont pas de corde.

**4. La forme de la moitié nord.** Soit P la moitié nord privée des R_j. Par 2, les R_j n'ont pas de point commun, donc P est un disque. Par 3, P est plat sauf en N, où l'angle total est 5 × 60° = 300°. En suivant son bord avec P à gauche, on lit cinq fois la même suite (par ρ) : en NO_j, angle intérieur 4 × 60° = 240° ; côté NO_j NE_j, de longueur 1 ; en NE_j, 240° ; demi-côté, jusqu'à E ; angle droit ; segment de E, de longueur L > 0 (par 2) ; angle droit ; demi-côté, jusqu'au NO suivant.

 *P ne dépend que de L.* Déroulons P autour de N dans le plan complexe, avec NO en 0 et NE en u = e^{iπ/6}. Les directions suivantes sont −30°, 60°, 150°, donc le NO suivant est u + L e^{iπ/3}. Passer d'une période à la suivante est la rotation de 60° autour de l'image z de N, donc z = i + L e^{2iπ/3}. Vu de z, l'angle du point courant du bord croît strictement : le produit vectoriel de (point − z) par la direction de marche est constant sur chaque morceau et vaut √3/2 + L, L/2, 3/2 + L√3/2 et L/2. Notons d le déroulement, défini sur le revêtement de P privé de N, avec d(N) = z. Faire un tour autour de N revient à une rotation autour de z. Le champ de vecteurs V = d − z est donc bien défini sur P (à cette rotation de la carte près), et continu ; il est nul en N, et aux autres points de P envoyés sur z, s'il y en a. Le produit vectoriel ci-dessus est strictement positif et P est à gauche du bord : V sort donc strictement de P le long de chaque morceau du bord, et des deux côtés de chaque coin. Partons d'un point de P et suivons −V : le déroulé va en ligne droite vers z, et le chemin ne peut pas quitter P. Il tend donc vers un zéro de V. Les points qui tendent vers un zéro donné forment un ouvert. P est connexe et réunion disjointe de ces ouverts : il n'y a qu'un zéro, N. Tout point de P autre que N est donc au bout d'un unique segment droit issu de N et contenu dans P. Il est déterminé par la direction de ce segment en N (300° de directions) et par sa longueur. Comme V sort strictement au bord, chaque direction rencontre le bord exactement une fois. Donc P est isométrique à la région r ≤ f(θ) du cône plat C d'angle 300°, où r = f(θ) est le bord, parcouru une seule fois.

 *P a des réflexions.* La période « demi-côté, L, demi-côté, côté » se lit de la même façon dans les deux sens. Donc, pour chaque j, P a une réflexion s_j, qui passe par N et le milieu de NO_j NE_j et échange ces deux coins.

 *s_j conserve le dessin de T'.* Dans le déroulement, les triangles de T' (ou leurs moitiés, au bord E) se placent de proche en proche sur le réseau triangulaire engendré par le côté [0, u]. La réflexion par rapport à la médiatrice de ce côté conserve ce réseau, et elle conserve le bord de P. Donc s_j envoie arêtes sur arêtes et sommets sur sommets.

**5. La symétrie.** Prolongeons s_j au sud par μ s_j μ ; les deux accords sur E sont assurés, car μ fixe E. Avec l'échange des coins de chaque R_i, on obtient un automorphisme de T' qui renverse l'orientation. Composé avec μ, il donne un demi-tour D_j qui échange NO avec SE et NE avec SO, et renverse l'ordre des R_i sur E autour de R_j. D_j envoie donc une corde + sur une diagonale +, et − sur −. Prenons j = 3. Comme τ décale les R_i d'un pas constant sur E, D_3 échange R_i et R_{6−i} : R_2 avec R_4 (signes −a, −a), R_0 avec R_1 (signes a, a). Par (6), D_3 conserve toutes les cordes de T. C'est une symétrie de F autre que l'identité : contradiction. ∎

Donc m ∈ {1, 3}, et l'ordre 2m est 2 ou 6.

### 6.6 Presque-miroirs

Soit φ un automorphisme partiel venant de ψ. Par le théorème 2, il retire un ensemble S de deux atomes et est égal à ψ ailleurs, quitte à échanger les noms p et q dans F_e, ce qui ne change ni l'ordre ni l'orientation (6.4).

- **Ordre 2.** Soit ψ' égal à ψ, ou à ψ après échange de p et q, tel que φ = ψ' hors de S. Par 6.4, ψ' est aussi une involution, donc φ(φ(x)) = x dès que x et φ(x) sont dans le domaine. Un atome gardé dont les trois voisins sont gardés n'est pas touché par la bascule : si S = {p, q}, ce n'est ni a, ni x, ni b, ni y ; si S = {a, b} ou {x, y}, ce n'est ni p, ni q, et les voisins de p et q encore présents gardent leurs voisins, avec les noms choisis. Son ordre cyclique est donc le même dans F et F_e, et ψ' le renverse. Donc φ est un presque-miroir.
- **Ordre 6.** Si φ était un presque-miroir, on aurait ψ²(x) = x pour tout atome x, sauf si x ou ψ(x) est dans S ∪ {p, q}, soit au plus huit exceptions. En dehors des six atomes des V_j, ψ² agit comme la rotation ρ, qui fixe au plus deux triangles. F aurait au plus 8 + 6 + 2 = 16 atomes : impossible. ∎

**Remarque.** L'hypothèse IPR ne sert qu'en 6.3 (v) à (vii), quand T' n'est pas connexe. Les autres parties valent pour tout fullerène sans symétrie : si T' est connexe, l'ordre est 2 ou 6.

## 7. Comment les cages ont été trouvées
`scripts/recherche.py` construit des cages à axe d'ordre 3 par un enroulement à trois bras (quatre orbites de pentagones), bascule une liaison, et cherche les bascules qui redonnent la même cage. L'enroulement ne produit pas toutes les cages à axe d'ordre 3 : l'absence d'exemple à une taille donnée ne prouve rien. De 60 à 270 atomes, il donne des contre-exemples à 128, 198, 206, 230 et 254 atomes seulement ; ceux à 206, 230 et 254 atomes n'ont pas été contrôlés par `verif.py`. `scripts/construit.py` refait les quatre fichiers.

## 8. Dépendances et points fragiles
- Le théorème 1 ne dépend que de la définition 3 de Pastorek et du programme de vérification.
- Les théorèmes 2 et 3 dépendent des trois faits cités au début du § 5, et du théorème de Whitney. Le théorème 3 dépend aussi des faits (c) et (d) du § 6.1 sur les rotations et réflexions de cartes de la sphère, cités sans preuve.
- Point le plus fragile : l'antériorité, car un dépôt Zenodo n'a été lu qu'en résumé.
- Ce qui ferait changer d'avis : un presque-miroir de déficience 2 dans l'une des quatre cages.

## 9. Relecture séparée
Un agent séparé (`relecture/RAPPORT.md`) a refait le théorème 1 avec un autre programme : mêmes résultats sur les quatre cages, et le même programme trouve bien six presque-miroirs sur une cage témoin à 98 atomes. Il a comparé le théorème 2 et une première version du théorème 3 à une recherche exhaustive : tous les fullerènes de 20 à 50 atomes et toutes les cages IPR de 60 à 96 atomes, accord total. Il a trouvé un trou dans le cas II.1, une imprécision dans le théorème 2 et une hypothèse fausse à 128 atomes dans la première version du théorème 3, corrigés ici. Il a proposé la preuve sans cette hypothèse.

Un deuxième agent (`relecture2/`) a contrôlé et complété cette preuve. Un troisième (`relecture3/`) a attaqué la version complétée : il a trouvé un pas affirmé sans preuve au § 6.5 (4) et des précisions à ajouter, toutes reportées ici, et aucune conclusion fausse. Le programme du troisième a testé tous les fullerènes sans symétrie de 20 à 56 atomes : aucun n'est IPR et seul l'ordre 2 y apparaît. Les deux agents ont aussi testé les quatre cages, et des cages symétriques construites exprès pour les cas des § 6.3 et 6.5. Le passage ajouté au § 6.5 (4) a été écrit par le troisième agent ; seul l'agent qui a rédigé cette note l'a relu. Rien n'est vérifié en Lean pour les théorèmes 2 et 3.

## 10. Relancer
`cd scripts && python3 verif.py cage128A.json cage128B.json cage198A.json cage198B.json`, comparer à `sortie-attendue.txt` (environ deux minutes). `python3 ordre.py` contrôle la forme des six automorphismes et l'ordre 6 (théorème 1), à comparer à `ordre-attendu.txt` : dans la première liste, quatre écarts nuls et deux écarts de deux atomes. Pour Lean : `lean lean/NearMirror.lean` avec la version 4.24.0 (environ une minute).
