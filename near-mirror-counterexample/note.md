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

**Théorème 3 [P].** Soit F un fullerène IPR sans symétrie avec d(F) = 2. Supposons (H) : aucune face de F n'est de côté ou de bout pour deux liaisons basculables différentes. Alors chaque ψ du théorème 2 renverse l'orientation et son ordre est 2, 6 ou 10. Il donne un presque-miroir si et seulement si son ordre est 2.

**Lecture.** L'ordre 6 correspond à une cage qui aurait un axe d'ordre 3 et un plan miroir perpendiculaire. Trois liaisons basculables coupent ce plan. Deux sont dans un sens et la troisième dans l'autre : aucune symétrie ne reste, mais tourner d'un tiers de tour en passant par le miroir ne change qu'une liaison. L'hypothèse (H) est vraie pour les deux cages à 198 atomes. Elle est fausse pour les deux cages à 128 atomes : le théorème 3 ne s'y applique pas, et l'ordre 6 y est constaté par le calcul. La conjecture confond donc « symétrie cachée » et « miroir caché » : la symétrie cachée peut être une rotation-réflexion.

**Non résolu.** Le cas d(F) = 3. Le théorème 3 sans l'hypothèse (H). L'ordre 10 : aucun exemple trouvé. Le plus petit contre-exemple : il a entre 120 et 128 atomes, d'après la vérification de Pastorek pour la borne basse. [G] Il existe des contre-exemples de taille arbitrairement grande.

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
Soit ψ : F_e → F. C'est un isomorphisme de graphes plans 3-connexes, donc de cartes. Notons C, D les pentagones de bout de e, A, B ses hexagones de côté. La bascule change seulement leurs tailles : dans F_e, A et B sont des pentagones, C et D des hexagones. Dans F_e, la liaison pq a donc C et D pour côtés, A et B pour bouts : elle est encore basculable. (F_e est un fullerène IPR, puisque isomorphe à F.)

**Remarque.** Deux liaisons basculables différentes n'ont pas d'atome commun : si elles partagent p, la face de bout de l'une en p est une face de côté de l'autre, donc à la fois pentagone et hexagone.

**Suite des images.** Soit V_i = ψ^i({p, q}) et m ≥ 1 le plus petit entier tel que V_m = V_0. Montrons que pour 1 ≤ i ≤ m, V_i est une liaison basculable de F. Pour i = 1, c'est l'image d'une liaison basculable de F_e. Supposons-le pour i < m. Alors V_i ≠ V_0, donc V_i est disjointe de {p, q} et c'est aussi une liaison de F_e. Par (H), aucune de ses faces de côté ou de bout n'est A, B, C ou D ; ces faces ont donc la même taille dans F_e. Donc V_i est basculable dans F_e et V_{i+1} l'est dans F.

**Contraction.** Les liaisons V_0, …, V_{m−1} sont deux à deux disjointes (elles sont différentes : si V_i = V_j avec i < j < m, alors V_{j−i} = V_0). Contractons-les dans F : on obtient une carte M avec m sommets w_i de degré 4. La même contraction dans F_e donne aussi M. Donc ψ induit un automorphisme σ de la carte M, avec σ(w_i) = w_{i+1} et σ(w_{m−1}) = w_0. En w_i, F choisit l'une des deux partitions sans croisement des quatre demi-liaisons en paires. F et F_e font le même choix sauf en w_0. Donc σ^m échange les deux partitions en w_0, et de même en chaque w_i. Alors σ^{2m} respecte tous les choix de F : c'est un automorphisme de F, donc l'identité.

**Orientation.** σ^m fixe w_0, échange les deux partitions et vérifie (σ^m)² = 1. Sur les quatre demi-liaisons en ordre cyclique, une rotation d'un quart de tour est d'ordre 4 et un demi-tour respecte les partitions. Donc σ^m renverse l'orientation. Donc σ la renverse aussi, et m est impair. L'ordre de σ divise 2m, n'est pas un diviseur de m puisque σ^m ≠ 1, et est un multiple de m par le cycle des w_i : c'est 2m. L'ordre de ψ sur les atomes est aussi 2m. En effet ψ et σ agissent de la même façon sur les atomes hors des V_i. Pour les bouts de V_0 : σ^m est une réflexion qui échange les deux partitions en w_0, donc elle fixe deux demi-liaisons opposées et échange les deux autres. Si elle fixe celles de a et b, ψ^m échange p et q ; si elle fixe celles de x et y, ψ^m fixe p et q. Dans les deux cas ψ^{2m} fixe p et q, donc aussi, en appliquant ψ, les atomes de chaque V_i.

**Valeurs de m.** Chaque V_i, 0 ≤ i < m, a deux pentagones de bout ; par (H), ils sont tous différents. (Les deux faces de bout d'une même liaison sont distinctes.) Donc 2m ≤ 12 et m ∈ {1, 3, 5}.

**Presque-miroir.** Si m = 1, ψ² = 1 et ψ renverse l'orientation : sa restriction est un presque-miroir. (Si S = {x, y}, il faut aussi échanger p et q ; comme ψ conserve {p, q}, cet échange commute avec ψ, et l'application obtenue est encore une involution qui renverse l'orientation.) Si m ≥ 3, supposons que l'automorphisme partiel φ : F − S → F − S' donné par ψ soit un presque-miroir. D'après le théorème 2, φ coïncide avec ψ sauf peut-être en p et q, dont les images peuvent être échangées. Alors ψ²(z) = z pour tout atome z sauf si z ou ψ(z) est dans S ∪ {p, q}, soit au plus huit exceptions. Écartons les atomes des V_i (au plus 10), les exceptions (au plus 8) et leurs voisins (au plus 24), soit au plus 42 atomes. F en a au moins 60, car ses 12 pentagones n'ont pas d'atome commun. Il reste donc un atome de M que σ² fixe avec ses trois liaisons, et σ² respecte l'orientation : σ² = 1, contre m ≥ 3. ∎

## 7. Comment les cages ont été trouvées
`scripts/recherche.py` construit des cages à axe d'ordre 3 par un enroulement à trois bras (quatre orbites de pentagones), bascule une liaison, et cherche les bascules qui redonnent la même cage. L'enroulement ne produit pas toutes les cages à axe d'ordre 3 : l'absence d'exemple à une taille donnée ne prouve rien. De 60 à 270 atomes, il donne des contre-exemples à 128, 198, 206, 230 et 254 atomes seulement ; ceux à 206, 230 et 254 atomes n'ont pas été contrôlés par `verif.py`. `scripts/construit.py` refait les quatre fichiers.

## 8. Dépendances et points fragiles
- Le théorème 1 ne dépend que de la définition 3 de Pastorek et du programme de vérification.
- Les théorèmes 2 et 3 dépendent des trois faits cités au début du § 5, et du théorème de Whitney.
- Point le plus fragile : l'antériorité, car un dépôt Zenodo n'a été lu qu'en résumé.
- Ce qui ferait changer d'avis : un presque-miroir de déficience 2 dans l'une des quatre cages.

## 9. Relecture séparée
Un agent séparé (`relecture/RAPPORT.md`) a refait le théorème 1 avec un autre programme : mêmes résultats sur les quatre cages, et le même programme trouve bien six presque-miroirs sur une cage témoin à 98 atomes. Il a comparé les théorèmes 2 et 3 à une recherche exhaustive : tous les fullerènes de 20 à 50 atomes et toutes les cages IPR de 60 à 96 atomes, accord total. Il a trouvé un trou dans le cas II.1, une imprécision dans le théorème 2 et l'échec de (H) à 128 atomes, corrigés ici. Son rapport propose aussi une preuve du théorème 3 sans (H), qui exclurait l'ordre 10 ; elle n'a pas encore été relue et n'est pas revendiquée ici.

## 10. Relancer
`cd scripts && python3 verif.py cage128A.json cage128B.json cage198A.json cage198B.json`, comparer à `sortie-attendue.txt` (environ deux minutes). `python3 ordre.py` contrôle la forme des six automorphismes et l'ordre 6 (théorème 1), à comparer à `ordre-attendu.txt` : dans la première liste, quatre écarts nuls et deux écarts de deux atomes. Pour Lean : `lean lean/NearMirror.lean` avec la version 4.24.0 (environ une minute).
