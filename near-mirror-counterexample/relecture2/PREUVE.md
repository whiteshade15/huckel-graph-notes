## 6. Preuve du théorème 3

**Théorème 3.** Soit F un fullerène à pentagones isolés (IPR), sans symétrie, et e une liaison telle que F_e soit isomorphe à F. Tout isomorphisme ψ : F_e → F renverse l'orientation et est d'ordre 2 ou 6. Les automorphismes partiels de déficience 2 qui en viennent (théorème 2) sont des presque-miroirs si et seulement si cet ordre est 2.

Aucune autre hypothèse n'est faite. L'ordre est celui de ψ comme permutation des atomes ; c'est aussi son ordre comme permutation des faces.

**Plan.** On passe au dual (6.1). On retire les arêtes que ψ déplace en suite ; ce qui reste, T', est conservé par ψ. On montre que T' est connexe (6.3), donc que ψ se comporte comme une symétrie ordinaire de T', d'ordre 2m avec m = 1, 3 ou 5 (6.4). Puis on exclut m = 5 (6.5).

### 6.1 Cadre

**Faits utilisés.** (a) Le dual T de F est une triangulation *simple* de la sphère (deux faces de F ont au plus une liaison commune). Ses sommets sont les faces de F, leurs degrés sont 5 ou 6, avec douze sommets de degré 5 ; ses triangles sont les atomes. IPR veut dire : deux sommets de degré 5 ne sont pas voisins ; alors F a au moins 60 atomes, donc T a au moins 32 sommets. (b) Whitney : un isomorphisme entre graphes plans 3-connexes respecte les faces. (c) Un automorphisme d'une carte connexe de la sphère (graphe plan connexe) qui respecte l'orientation et fixe un brin est l'identité ; s'il n'est pas l'identité, il fixe exactement deux cellules (sommets, arêtes ou faces), et ses puissances non triviales fixent les mêmes. On dira « rotation ». (d) Un automorphisme qui renverse l'orientation, de carré 1, et qui fixe un point, est une réflexion : ses points fixes forment un cercle.

**Bascule.** Soit AB l'arête de T duale de e, et ABC, ABD ses deux triangles. A, B, C, D sont distincts. La bascule remplace AB par CD et donne T_e, dual de F_e. Comme F_e est un fullerène, T_e est simple, donc CD n'est pas une arête de T. Les degrés étant 5 ou 6 avant et après, A et B sont de degré 6 dans T, C et D de degré 5. Par (b), ψ donne un isomorphisme de cartes T_e → T, réalisé par un homéomorphisme h de la sphère. T_e et T ont les mêmes sommets.

**Suite des cordes.** Posons g_0 = CD et g_k = ψ^k(g_0). Une arête de T autre que AB est aussi une arête de T_e, donc son image est une arête de T. Les g_k avec k ≥ 1 restent donc des arêtes de T tant qu'on n'a pas rencontré AB. On rencontre AB : sinon la suite se répéterait, g_i = g_j avec 1 ≤ i < j, et g_0 = g_{j−i} serait une arête de T. Soit M ≥ 1 le premier indice avec g_M = AB. Les paires g_0, …, g_M sont toutes différentes. (1)

Posons T' = T − {g_1, …, g_M} = T_e − {g_0, …, g_{M−1}}. Donc h conserve T'. On appelle *cordes* les arêtes g_1, …, g_M de T, et *régions* les faces de T' qui contiennent des cordes. Toutes les autres faces de T' sont des triangles.

**Les régions.** Les arêtes CD et AB sont dans la même région, R_0. Comme h envoie g_k sur g_{k+1}, il permute les régions en un seul cycle R_0 → R_1 → … → R_{r−1} → R_0, et chacune contient c = M/r cordes. Posons η = h^r. Il conserve chaque région. Dans R_0, il envoie g_0 → g_r → g_{2r} → … → g_{cr} = AB. Les cordes de R_0 dans T_e sont tous les termes de cette suite sauf le dernier, celles de T tous les termes sauf le premier. (2)

T' n'est pas supposé connexe. Un bord de région peut a priori repasser par un même sommet : on parle donc de *coins* (positions sur le bord), et non de sommets.

### 6.2 Si R_0 est un disque, elle a une seule corde

R_0 est un polygone à c + 3 coins, triangulé par ses c cordes, et η agit sur ces coins par une rotation ou une réflexion du polygone. Par (2), toutes les cordes de R_0, dans T comme dans T_e, coupent le bord en morceaux de mêmes longueurs. Si c ≥ 2, une triangulation de polygone a une corde qui détache un seul coin (longueur 2) ; donc toutes les cordes font de même. Deux cordes qui ne se croisent pas détachent deux coins non voisins, donc 2c ≤ c + 3 et c ≤ 3.

- **c = 3.** Les trois cordes forment un triangle dans un hexagone. En basculer une donne une corde de longueur 3 : exclu.
- **c = 2.** R_0 est un pentagone et ses deux cordes partent d'un même coin. Les cinq diagonales du pentagone forment un cycle, où deux diagonales voisines sont celles qui ne se croisent pas ; g_0, g_r, g_{2r} y sont consécutives et η avance d'un cran, donc η est une rotation d'ordre 5 du pentagone. Si deux coins étaient un même sommet, les cinq le seraient (5 est premier) et T aurait une boucle. Les cinq coins sont donc cinq sommets, de même degré d dans T'. Les cordes de R_0 leur ajoutent 2, 1, 1, 0, 0.
  - Si aucune autre région ne touche ces sommets, deux degrés de T diffèrent de 2 : impossible avec 5 et 6.
  - Sinon r ≥ 2. T' est connexe, car toutes les régions sont des disques, images de R_0. η est une rotation de T' qui fixe toutes les régions : r = 2, par (c). Les coins de R_1 = h(R_0) forment aussi une orbite de η. Ils ne sont pas disjoints de ceux de R_0 : ce sont les mêmes. Le bord de R_1 est alors un pentagone conservé par η sur les mêmes cinq sommets, sans croisement et hors de R_0 : une diagonale croiserait son image par η, donc c'est le bord de R_0. T aurait 5 sommets : impossible.

Donc c = 1. R_0 est le quadrilatère ACBD.

### 6.3 R_0 est un disque

Supposons le contraire. Le bord de R_0 a b ≥ 2 composantes, et chacune appartient à une composante connexe différente de T' (un *morceau*). Ce bord peut être un sommet isolé (longueur 0). Si L est la somme des longueurs, compter les côtés des triangles de R_0 et la caractéristique d'Euler 2 − b donne

 c = L + 3b − 6. (3)

**Chaque corde joint deux bords différents, g_0 aussi.** Si une corde a ses deux bouts sur le même bord, elle sépare R_0. Comme η passe de l'une à l'autre par (2), toutes la sépareraient ; aucune corde ne relierait deux bords, et R_0 coupée par ses cordes ne serait pas faite de triangles. (4)

**Remarque (R).** Si η ne laisse pas chaque bord de R_0 à sa place, alors r = 1. En effet, si r ≥ 2, R_1 est du côté d'un seul bord de R_0 ; η conserve R_0 et R_1, donc ce bord. Pour b = 2, il conserverait alors les deux.

**Cas b ≥ 3.** Le dual de R_0 (un point par triangle, un lien par corde) est connexe, aucun de ses liens ne le coupe en deux par (4), et il a b − 1 ≥ 2 cycles indépendants. Un de ses points a donc trois liens : un triangle a trois cordes pour côtés, et par (4) trois bords sont joints deux à deux. Soit Γ le graphe dont les points sont les bords et dont les liens sont les images par les puissances de η de la paire de bords joints par g_0. Il contient tous les bords joints par une corde ; il est donc connexe et contient un triangle. Un groupe cyclique y agit avec une seule orbite de liens. S'il y avait deux orbites de points, Γ serait biparti, sans triangle. Donc η fait tourner les b bords, les liens joignent i à i + s modulo b avec s premier à b, et un triangle impose 3s ≡ 0. Donc b = 3 et η fait tourner les trois bords. Par (R), r = 1 ; T' a trois morceaux, images les uns des autres, de même longueur de bord ℓ. Par (3), M = c = 3ℓ + 3. Soit ω l'ordre de h³ sur un morceau ; c'est le même pour les trois, donc ψ^{3ω} fixe tous les sommets, et (1) donne M + 1 ≤ 3ω, donc ω ≥ ℓ + 2. Or h³ conserve le bord du morceau : si ℓ = 0, ω = 1 ; sinon ω divise ℓ (rotation) ou 2 (réflexion). Impossible.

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

*(viii) Le tube et le demi-tour.* Du côté de K, on a compté 1 + 5 = 6 sommets de degré 5 ; de même du côté de K*. Tous les autres sommets sont de degré 6. Épluchons T_0 à partir de Z comme en (v) : degré 4 sur le bord, rotation d'ordre 11 qui ne fixe aucun sommet de T_0, pas de diagonale entre deux sommets de Z (elle croiserait son image, ou doublerait une arête de Z). Dès qu'un v_i est sur Z*, tous y sont et leur cycle est Z*. Sinon ils sont de degré 6 et on continue. Donc on trouve des cycles successifs de 11 sommets, de degré 6, jusqu'à Z*. Donc T_0 est un tube droit : ses sommets sont (t, i), 0 ≤ t ≤ k, i modulo 11, et (t, i) est voisin de (t, i ± 1), (t + 1, i) et (t + 1, i + 1). Pour tout a modulo 11, D_a : (t, i) → (k − t, a − i) est un automorphisme de T_0, de carré 1, qui respecte l'orientation et échange Z et Z*.
 Soit Δ la réunion de K et de R_0 triangulée comme dans T, et Δ* celle de K* et R_1. Le mot de R_0 et celui de R_1 sont donnés par (5) : ils sont égaux, à rotation près, dans les deux sens de lecture (la bascule ne change ce mot que par une rotation). Les roues ont toutes les symétries de l'hexagone. Il existe donc un isomorphisme f : Δ → Δ* qui respecte l'orientation. Il envoie Z sur Z* comme un certain D_a. L'application égale à f sur Δ, à D_a sur T_0 et à f⁻¹ sur Δ* est cohérente, car D_a est de carré 1. C'est un automorphisme de T autre que l'identité, donc une symétrie de F : exclu. ∎

### 6.4 Orientation et ordre

Toutes les régions sont donc des disques : T' est connexe, c = 1, r = M ; notons m ce nombre. Chaque R_j est un quadrilatère formé des deux triangles qui bordent une corde. Ces deux triangles sont les atomes de V_j = ψ^j({p, q}), car h envoie les triangles de T_e sur ceux de T. **Les paires V_0, …, V_{m−1} sont donc disjointes, et V_m = V_0.**

Soit τ l'automorphisme de la carte T' donné par ψ, et μ = τ^m. Il conserve chaque R_j et y agit de la même façon à un changement de nom près (conjugaison par τ^j). Dans R_0 il envoie CD sur AB, donc il échange les deux diagonales. Ce n'est pas un quart de tour : μ² serait un demi-tour dans chaque R_j, conserverait donc toutes les cordes de T, et serait une symétrie de F non triviale. Donc μ est la réflexion du quadrilatère par rapport à la droite qui joint les milieux de deux côtés opposés. Ainsi μ renverse l'orientation et μ² = 1. Donc τ = ψ **renverse l'orientation et m est impair**. L'ordre de τ divise 2m, ne divise pas m, et est un multiple de m (cycle des R_j) : c'est 2m.

Si m ≥ 3, ρ = τ² est une rotation de T' d'ordre m. Elle fixe exactement deux cellules. Ce ne sont pas des arêtes (m est impair) ni des R_j (elle les permute en un seul cycle). Ce sont donc des triangles, et alors m = 3, ou des sommets dont le degré dans T' est un multiple de m, et ce degré est entre 1 et 6. Donc **m ∈ {1, 3, 5}**.

**Sur les atomes, l'ordre de ψ est aussi 2m.** Hors des V_j, un atome est un triangle de T' et ψ y agit comme τ ; et ψ^m conserve chaque paire V_j, donc ψ^{2m} en fixe les deux atomes. Donc ψ^{2m} = 1. Si ψ^k = 1, les V_j imposent que m divise k. Reste à voir que ψ^m ≠ 1. Sinon μ conserverait chaque triangle de T'. Un tel triangle aurait un sommet x fixé par μ, les deux autres étant échangés ; x n'est pas un coin d'un R_j (μ déplace tous ces coins), donc au moins cinq triangles de T' entourent x, tous conservés ; or une réflexion en conserve au plus deux. T' n'aurait donc aucun triangle et F aurait 2m ≤ 10 atomes : impossible. Tout cela reste vrai si l'on échange les noms p et q dans F_e.

### 6.5 m = 5 est impossible

Supposons m = 5. Donnons à chaque triangle de T' des côtés de longueur 1, et à chaque R_j la forme d'un carré de côté 1 : τ devient une isométrie. ρ fixe deux sommets N et S, de degré 5 dans T'. τ les échange : sinon τ, qui renverse l'orientation, agirait sur les cinq arêtes de N par une réflexion, et τ² = 1. Donc μ = τ⁵ les échange aussi. μ est une réflexion, dont le cercle E coupe chacun des cinq R_j selon le segment qui joint les milieux de deux côtés opposés, et sépare la sphère en deux moitiés, l'une contenant N et l'autre S.

Orientons E. Notons NO_j, NE_j les coins de R_j du côté de N, dans ce sens, et SO_j = μ(NO_j), SE_j = μ(NE_j). La corde de R_j dans T est NO–SE (signe +) ou NE–SO (signe −). Comme τ = μρ⁻², τ garde le sens de E et échange nord et sud : il échange + et −. Dans T_e, seul le signe de R_0 est changé. Puisque ψ envoie T_e sur T, les signes de R_0, R_1, R_2, R_3, R_4 dans T sont a, a, −a, a, −a. (6)

**1. N n'est pas un coin.** Sinon, par ρ, il est le même coin (NO ou NE) des cinq R_j, et (6) lui donne 2 ou 3 cordes : degré 7 ou plus. Donc N et S n'ont pas de corde et sont de degré 5 dans T.

**2. Les dix sommets NO_j, NE_j sont distincts.** Les NO_j sont une orbite de ρ de cinq sommets, les NE_j aussi. Si ces orbites coïncident, NO_j = NE_{j+k} pour un k fixe, non nul modulo 5 (les indices suivant l'ordre des R_j sur E). Ce sommet reçoit une corde si R_j est + et une si R_{j+k} est −. Les signes n'étant pas constants et 5 étant premier, l'un de ces sommets en reçoit deux et un autre aucune. Ils ont le même degré dans T' : impossible avec 5 et 6.

**3. Les degrés.** Dans l'orbite des NO_j, tous ont le même degré dans T' et certains ont une corde, d'autres non. Donc ce degré est 5 ; de même pour les NE_j, et au sud. Chaque R_j a deux coins sans corde, de degré 5 dans T : cela fait 10 pentagones, plus N et S, donc 12. **Tous les autres sommets sont de degré 6**, et n'ont pas de corde.

**4. La forme de la moitié nord.** Soit P la moitié nord privée des R_j. Par 2, les R_j n'ont pas de point commun, donc P est un disque. Par 3, P est plat sauf en N, où l'angle total est 5 × 60° = 300°. En suivant son bord avec P à gauche, on lit cinq fois la même suite (par ρ) : en NO_j, angle intérieur 4 × 60° = 240° ; côté NO_j NE_j, de longueur 1 ; en NE_j, 240° ; demi-côté, jusqu'à E ; angle droit ; segment de E, de longueur L > 0 (par 2) ; angle droit ; demi-côté, jusqu'au NO suivant.

 *P ne dépend que de L.* Déroulons P autour de N dans le plan complexe, avec NO en 0 et NE en u = e^{iπ/6}. Les directions suivantes sont −30°, 60°, 150°, donc le NO suivant est u + L e^{iπ/3}. Passer d'une période à la suivante est la rotation de 60° autour de l'image z de N, donc z = i + L e^{2iπ/3}. Vu de z, l'angle du point courant du bord croît strictement : le produit vectoriel de (point − z) par la direction de marche est constant sur chaque morceau et vaut √3/2 + L, L/2, 3/2 + L√3/2 et L/2. En coordonnées polaires autour de N, le bord est donc une courbe r = f(θ), parcourue une seule fois quand θ augmente de 300°. Soit C le cône plat d'angle 300°. Le déroulement P → C est un homéomorphisme local, y compris en N, et envoie le bord de P bijectivement sur la courbe fermée r = f(θ). Le nombre d'antécédents d'un point hors de la courbe est son nombre de tours, 1 dedans et 0 dehors. Donc P est isométrique à la région r ≤ f(θ).

 *P a des réflexions.* La période « demi-côté, L, demi-côté, côté » se lit de la même façon dans les deux sens. Donc, pour chaque j, P a une réflexion s_j, qui passe par N et le milieu de NO_j NE_j et échange ces deux coins.

 *s_j conserve le dessin de T'.* Dans le déroulement, les triangles de T' (ou leurs moitiés, au bord E) se placent de proche en proche sur le réseau triangulaire engendré par le côté [0, u]. La réflexion par rapport à la médiatrice de ce côté conserve ce réseau, et elle conserve le bord de P. Donc s_j envoie arêtes sur arêtes et sommets sur sommets.

**5. La symétrie.** Prolongeons s_j au sud par μ s_j μ ; les deux accords sur E sont assurés, car μ fixe E. Avec l'échange des coins de chaque R_i, on obtient un automorphisme de T' qui renverse l'orientation. Composé avec μ, il donne un demi-tour D_j qui échange NO avec SE et NE avec SO, et renverse l'ordre des R_i sur E autour de R_j. D_j envoie donc une corde + sur une diagonale +, et − sur −. Prenons j = 3. Comme τ décale les R_i d'un pas constant sur E, D_3 échange R_i et R_{6−i} : R_2 avec R_4 (signes −a, −a), R_0 avec R_1 (signes a, a). Par (6), D_3 conserve toutes les cordes de T. C'est une symétrie de F autre que l'identité : contradiction. ∎

Donc m ∈ {1, 3}, et l'ordre 2m est 2 ou 6.

### 6.6 Presque-miroirs

Soit φ un automorphisme partiel venant de ψ. Par le théorème 2, il retire un ensemble S de deux atomes et y est égal à ψ ailleurs, quitte à échanger les noms p et q dans F_e, ce qui ne change ni l'ordre ni l'orientation (6.4).

- **Ordre 2.** ψ² = 1, donc φ(φ(x)) = x dès que les deux membres existent. Un atome dont les trois voisins ne sont pas retirés a le même ordre cyclique de voisins dans F et dans F_e, et ψ le renverse. Donc φ est un presque-miroir.
- **Ordre 6.** Si φ était un presque-miroir, on aurait ψ²(x) = x pour tout atome x, sauf si x ou ψ(x) est dans S ∪ {p, q}, soit au plus huit exceptions. En dehors des six atomes des V_j, ψ² agit comme la rotation ρ, qui fixe au plus deux triangles. F aurait au plus 8 + 6 + 2 = 16 atomes : impossible. ∎

**Remarque.** L'hypothèse IPR ne sert qu'en 6.3 (v) à (vii), quand T' n'est pas connexe. Les autres parties valent pour tout fullerène sans symétrie : si T' est connexe, l'ordre est 2 ou 6.
