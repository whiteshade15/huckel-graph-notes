# Relecture adverse de « La conjecture des presque-miroirs est fausse »
30 décembre 2026. Relecture faite par une IA, pas par un spécialiste.

## Verdict
- **Théorème 1 (réfutation) : tient.** Refait par un programme séparé, même résultat pour les quatre cages. Le contre-exemple tombe exactement dans l'énoncé de l'article.
- **Théorème 2 : vrai**, avec un trou réparable en trois lignes (cas II.1) et une imprécision d'énoncé.
- **Théorème 3 : vrai mais mal ajusté.** L'hypothèse (H) est **fausse pour les deux cages à 128 atomes** : le théorème ne couvre pas l'exemple principal. J'ai trouvé une preuve sans (H), qui exclut aussi l'ordre 10 (§ 4). À faire relire.
- **Lean : compile, sans `sorry`** ; énoncé fidèle à la définition 3. Trois points restent hors de Lean (§ 5).
- **Antériorité** : aucune réfutation trouvée. Un dépôt Zenodo n'a pas pu être lu (erreur 429).

## 1. Énoncé
Relu dans l'article (définition 1, théorème 4, définition 3, conjecture 1, 727 cages, 118 atomes) : la note est fidèle. La conjecture demande un presque-miroir de déficience d(F) ; ici d(F) = 2 et aucun n'existe. Rien n'exige S = S' dans l'article, et la note ne l'exige pas non plus.

## 2. Théorème 1
`verif_indep.py` lit seulement la liste des voisins. Il recalcule le plan et les faces (networkx), vérifie 3-connexité, 12 pentagones isolés, |Aut| = 1, puis cherche tous les isomorphismes (VF2) entre toutes les paires supprimées de même profil. Le profil est un code exact, sans hachage.

| cage | déficience 1 | déficience 2 | presque-miroirs |
|---|---|---|---|
| 128A, 128B, 198A, 198B | 0 | 6 chacune | 0 |

Témoin positif : sur une cage IPR à 98 atomes sans symétrie, le même programme trouve 6 automorphismes partiels, tous presque-miroirs. Il sait donc les voir.

## 3. Erreurs et corrections, par gravité
1. **(Importante) (H) est fausse pour 128A et 128B.** Elles ont 6 liaisons basculables, et des faces servent deux fois. (H) est vraie pour 198A et 198B (`ordre6.py`). Correction : prendre l'énoncé du § 4, ou dire que le théorème 3 ne s'applique pas aux cages à 128 atomes.
2. **(Moyenne) Trou dans II.1 : « u est dans T_a » n'est pas justifié.** Il faut exclure u dans T_b. Preuve : alors a1 et a2 seraient sur des faces R1, R2 autour de b. Si R1 = R2, cette face et celle de a1, a, a2 contredisent (*). Sinon R1, R2 et la face Q de a1, a, a2 se touchent deux à deux, donc ont un atome commun w (observation 4b). b n'est pas sur Q, donc w est l'autre bout de la liaison commune à R1 et R2. Q ∩ R1 est une liaison contenant a1 et w, Q ∩ R2 une liaison contenant a2 et w : a, a1, w, a2 est un cycle de longueur 4, impossible. De même pour v.
3. **(Moyenne) Théorème 2, cas {x, y}.** Avec p relié à x et b, F_e − {x, y} et F − {x, y} ne coïncident qu'après échange de p et q. Écrire « à l'échange des noms p et q près dans F_e ». Mon test par force brute a échoué avant cette correction, et réussi après.
4. **(Mineure) Ordre de ψ sur les atomes.** « Fixe aussi les bouts de chaque V_i, qui ont des voisins différents » ne suffit pas, car ψ n'est pas un automorphisme de F. Suivre les bouts : σ^m est la réflexion qui fixe a et b (alors ψ^m échange p et q) ou x et y (alors ψ^m les fixe) ; dans les deux cas ψ^{2m} fixe p et q.
5. **(Mineure) Plongement de G.** Dire que G n'a pas de cycle fait seulement d'atomes de degré 2 : il alternerait a_i, b_j et donnerait un cycle de longueur 4.
6. **(Mineure) État de l'art.** Zenodo 24714172 est maintenant lu (version 1.0.1 du 9 décembre, première publication le 2 décembre selon le texte, le 1er selon OpenAlex). Il demande explicitement si un automorphisme partiel entre paires distinctes peut renverser l'orientation sans être auto-inverse : la note répond oui. Il demande aussi si chaque cage de profondeur 2 a exactement trois paires : non, la cage à 98 atomes ci-dessus en a six.

Les cas I, II.2 et III, l'unicité du plongement et la remarque du § 6 résistent.

**Force brute sur les théorèmes 2 et 3** (`force_brute.cpp`, générateur par spirales écrit pour l'occasion). Tous les automorphismes partiels de déficience 1 et 2 sont comparés, application par application, à ceux que donnent les bascules : accord total.

| cages | sans symétrie | de profondeur 2 | ordres vus |
|---|---|---|---|
| tous les fullerènes de 20 à 50 atomes | 463 | 59 | 2 seulement |
| toutes les cages IPR de 60 à 96 atomes | 269 | 9 | 2 seulement |

Les nombres de cages, de cages sans symétrie et de profondeur 2 pour 84 à 96 atomes sont ceux de la table 1 de l'article.

## 4. Théorème 3 sans (H), et sans l'ordre 10
**Énoncé.** Soit F un fullerène IPR sans symétrie avec d(F) = 2. Tout ψ : F_e → F renverse l'orientation et est d'ordre 2 ou 6. Il donne un presque-miroir si et seulement si son ordre est 2.

**Cadre.** T est la triangulation duale : un sommet par face de F, un triangle par atome. La bascule de e remplace l'arête AB par CD et donne T_e. Posons g_0 = {C, D} et g_k = ψ^k(g_0). Une arête de T autre que AB est aussi dans T_e, donc son image est dans T. Comme g_0 n'est pas une arête de T, la suite g_1, g_2, … reste dans T jusqu'à un premier g_M = AB. Donc ψ est un automorphisme du graphe plan T' = T − {g_1, …, g_M} = T_e − {g_0, …, g_{M−1}}. Appelons régions les morceaux de la sphère hors de T' qui contiennent un g_k (« cordes »). ψ, vu comme homéomorphisme h, les permute en un seul cycle R_0, …, R_{r−1}. Chacune a c = M/r cordes. η = h^r conserve R_0, envoie la triangulation basculée de R_0 sur la triangulation d'origine, et relie g_0 et toutes les cordes de R_0 en une seule suite.

**A. Si les régions sont des disques (T' connexe), alors c = 1.** R_0 est un polygone à c + 3 coins, et η agit sur ses coins par rotation ou réflexion. Toutes ses cordes et g_0 ont donc la même longueur. Une triangulation a une corde de longueur 2 (une « oreille »), donc toutes le sont. Alors 2c ≤ c + 3, et c ≤ 3.
- c = 3 : un triangle dans un hexagone ; en basculer une corde donne la longueur 3, impossible.
- c = 2 : un pentagone et deux cordes issues d'un coin ; η est une rotation d'ordre 5. Les cinq coins ont le même degré dans T', et reçoivent 2, 1, 1, 0, 0 cordes de R_0. Si aucune autre région ne les touche, deux faces de F diffèrent de 2 côtés, impossible avec 5 et 6. Sinon, η fixe toutes les régions et une rotation n'a que deux points fixes, donc r = 2 ; les coins de R_1 sont disjoints de ceux de R_0 (même contradiction) ou les mêmes, et F aurait 5 faces.

**B. Si T' n'est pas connexe, F a une symétrie.** R_0 a b ≥ 2 bords. Si une corde séparait R_0, toutes le feraient et R_0 serait un disque. Donc chaque corde joint deux bords différents.
- *b ≥ 3.* Le dual de R_0 n'est pas un cycle et n'a pas d'arête de coupure, donc un triangle a trois cordes, et trois bords sont joints deux à deux. Le graphe des bords est connexe et ses arêtes forment une seule orbite d'un groupe cyclique : c'est donc un triangle, b = 3, et η fait tourner les trois bords. Alors r = 1 : sinon η fixerait R_0 et R_1, donc le bord de R_0 tourné vers R_1. Les trois morceaux de T' sont isomorphes, de bord ℓ ; c = 3ℓ + 3. Si ω est l'ordre de ψ³ sur un morceau, la suite des g_k a au plus 3ω − 1 cordes. Or ω divise ℓ (rotation) ou vaut au plus 2 (réflexion) : impossible.
- *b = 2, η échange les bords.* De même r = 1, c = 2ℓ ≤ 2ω − 1 : impossible.
- *b = 2, η garde les bords,* de longueurs ℓ1 et ℓ2, avec c = ℓ1 + ℓ2. Si η renverse l'orientation, c ≤ 1 : impossible. Sinon tous les sommets d'un bord sont dans une même orbite, donc le bord est un cycle simple (ou une seule arête) et η y est d'ordre ℓ_i. La suite des côtés autour de l'anneau est décalée de s par η, avec pgcd(s, c) = 1, et change seulement par l'échange de deux lettres voisines. Donc s·ℓ1 ≡ ±1 (mod c), pgcd(ℓ1, ℓ2) = 1, et cette suite est unique à rotation près et symétrique par réflexion.
  - Le graphe des morceaux et des régions est un arbre, et h agit transitivement sur les régions : c'est une étoile, de centre T_0 si r ≥ 2. Si r ≥ 3, η fixerait trois régions autour de T_0 : impossible. Donc r ≤ 2.
  - Un morceau au bout a une rotation d'ordre ℓ1 ≤ 6. F étant IPR, une coupe de 5 ou 6 liaisons isole une face. Ce morceau est donc une arête (ℓ1 = 2), un triangle (3), ou une face et ses voisines (5 ou 6). Si r = 1, F a au plus 24 atomes : exclu.
  - Si r = 2 : chaque bord contient un pentagone et un hexagone (A ou B, et C ou D, y ont chacun un sommet). Pour ℓ1 = 5, le pentagone central toucherait un pentagone : exclu. Avec j pentagones sur le bord de longueur ℓ1, compter les atomes donne ℓ0 = 7 (arête), 8 (triangle) ou 12 − j avec 1 ≤ j ≤ 3 (hexagone). Le bord de T_0 a ℓ0 − ℓ1 pentagones, jamais voisins, donc ℓ0 ≤ 2ℓ1 : il reste l'hexagone. pgcd(6, 12 − j) = 1 force j = 1 et ℓ0 = 11. (Si les deux bords de T_0 se touchent, ils coïncident et F a moins de 60 atomes.)
  - Les deux bouts portent alors 6 pentagones chacun. T_0 est donc un tube droit d'hexagones de tour 11. Ses 11 demi-tours autour d'un axe perpendiculaire échangent les bouts. L'un d'eux amène le premier bout sur le second, et comme c'est une involution, le second sur le premier. F a donc une symétrie : exclu.

**C. Conclusion.** Donc T' est connexe et c = 1 : les atomes de V_0, …, V_{m−1} sont tous distincts (m = r = M) sans hypothèse (H). La preuve de la note (contraction, orientation) s'applique : ψ renverse l'orientation, m est impair, son ordre est 2m. Si m ≥ 3, σ² est une rotation d'ordre m de la sphère. Ses deux points fixes sont des sommets de T' de degré multiple de m, ou, si m = 3, des centres de triangles. Un degré est au plus 6 : m ∈ {1, 3, 5}.

**D. m = 5 est impossible.** Les points fixes de σ² sont deux faces N et S, de degré 5 dans T'. μ = σ⁵ est une réflexion ; son cercle E passe par les cinq quadrilatères R_j ; σ échange N et S. Notons NO, NE, SE, SO les coins de R_j. La corde de R_j est NO–SE (signe +) ou NE–SO (signe −). σ change le signe à chaque pas, sauf un : les signes de R_0 à R_4 sont a, a, −a, a, −a.
1. *N n'est pas un coin.* Sinon il l'est des cinq R_j et reçoit 2 ou 3 cordes : 7 côtés ou plus. Donc N et S sont des pentagones.
2. *Les coins NO et NE sont dix faces différentes.* Sinon les deux orbites coïncident avec un décalage non nul le long de E ; comme les signes ne sont pas constants, un coin reçoit 2 cordes et un autre 0 : impossible avec 5 et 6.
3. *Tailles.* Chaque orbite de coins contient les deux signes. Donc un coin a 6 côtés avec corde et 5 sans. Cela fait 10 pentagones, plus N et S : 12. Toutes les autres faces sont des hexagones.
4. *Géométrie.* Donnons à chaque triangle des côtés 1. La moitié nord, hors des R_j, est un disque plat avec une seule pointe N, d'angle 300°. Son bord répète cinq fois : un demi-côté, un angle de 240° (NO), un côté NO–NE, un angle de 240° (NE), un demi-côté, un angle droit, un segment de E de longueur L, un angle droit. L > 0 d'après 2. En développant depuis N, posons B = 0 pour NO et u = e^{iπ/6} pour NE. Le coin NO suivant est u + L·e^{iπ/3}, et N est à i + L·e^{2iπ/3}. Vu de N, l'angle croît strictement le long du bord : les produits vectoriels par morceau valent √3/2 + L, L/2 et 3/2 + L√3/2. Le disque est donc la région étoilée limitée par cette courbe. Il ne dépend que de L et est symétrique par rapport à la droite passant par N et le milieu de NO–NE.
5. *Symétrie.* Cette réflexion garde l'arête NO–NE, donc toute la triangulation. Composée avec μ, elle donne un demi-tour qui envoie NO sur SE et NE sur SO, donc garde les signes. On choisit celui qui fixe R_3 : il échange R_4 et R_2 (signes −a, −a), et R_0 et R_1 (a, a). C'est une symétrie de F autre que l'identité : contradiction. ∎

**Contrôles par calcul.**
- `ordre10.py` : parmi les cages à axe d'ordre 5 obtenues par enroulement (30 à 260 atomes), l'ordre 10 apparaît seulement à 110 et 260 atomes, et chaque cage a exactement 2 symétries. La géométrie de D prévoyait n = 30(k+1)² − 10 avec L = k√3, soit 110 puis 260.
- `force_brute.cpp` : le cas B existe bien pour des cages symétriques. La seule vue parmi les cages IPR de 60 à 96 atomes a 90 atomes, 17 cordes par anneau et r = 2, comme prévu pour (6, 11). Omettre ce cas serait donc une vraie faute.
- Hors IPR, je n'ai pas de preuve. Aucun contre-exemple sans symétrie jusqu'à 50 atomes.

## 5. Fichier Lean
Compilé ici en 57 s. `counterexample` dépend seulement de `propext` et `Quot.sound`.
- `PartialAut` : application injective hors de {s, t}, qui conserve voisins et non-voisins. C'est la définition de l'article en déficience 2 (1 si s = t).
- `NearMirror` : les deux conditions de la définition 3 ; `j + 2*i` modulo 3 est bien le renversement cyclique.
- `Aut` : hypothèse plus faible qu'un automorphisme, donc résultat plus fort.
- La table T a les mêmes voisins que `cage128A.json`, dans l'ordre cyclique du plan, avec le même sens pour les 128 atomes (`lean_table.py`).

**Hors de Lean :**
1. *d(F) ≥ 2.* Lean exclut les presque-miroirs de déficience 1, pas tous les automorphismes partiels de déficience 1. Cela vient du lemme 2 de l'article : court, à ajouter.
2. *F est un fullerène au sens plein.* `faces_ok` compte les faces, mais la connexité, la 3-connexité et la formule d'Euler ne sont pas énoncées. La connexité est contenue dans `order_ok`. Le lien « ordre de la table = ordre canonique du plan » utilise Whitney.
3. Les autres cages, « exactement six », et les théorèmes 2 et 3.

Écrire donc « le cœur du théorème 1 est vérifié en Lean », pas « la réfutation entière ».

## 6. Antériorité
OpenAlex (4 formulations), web (2), dépôts GitHub (3) : aucune réfutation vue. arXiv:2612.05515 (même auteur que la conjecture, sur la profondeur des graphes en général), non cité par la note, ne parle pas de fullerènes d'après un résumé automatique ; à citer.

## 7. Non vérifié
- Zenodo 24778735 : un essai, erreur 429. Les fichiers joints à 24714172 n'ont pas été ouverts.
- La preuve du § 4 n'a été relue par personne d'autre. Les parties B et D sont à relire en premier.
- La recherche de contre-exemples a été relancée de 60 à 134 atomes seulement (128 confirmé, rien avant) ; pas de 136 à 200.
- Le cas d(F) = 3, l'existence d'une infinité de contre-exemples, et le plus petit contre-exemple (120 à 128 atomes).
- Les faits cités (connexité cyclique, coupes des cages IPR, Whitney) sont repris des sources, non redémontrés.
