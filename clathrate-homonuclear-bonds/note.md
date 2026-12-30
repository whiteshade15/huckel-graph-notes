# Clathrate de type I à deux espèces : combien de liaisons entre atomes identiques au minimum ?
Cyrus White (whiteshade15), 30 décembre 2026.
Statuts : [P] prouvé ici, [C] cité et lu, [S] supposé ou lu en partie, [Calculé] sortie d'un programme sans certificat.

> **Réserves.** Nous n'affirmons pas que ce résultat est nouveau. L'article de Došlić et Vukičević (2007), le plus proche par son titre, n'a pas pu être lu ; celui de 2020 sur Cs8In27Sb19 n'a été lu qu'en partie. Les preuves n'en dépendent pas. Restent ouverts : la liste de tous les arrangements à 20, et les clathrates de type II et H. Textes et relectures ont été produits avec l'aide d'une IA ; aucun spécialiste ne les a relus.

## 1. Question
Le réseau hôte du clathrate de type I (groupe Pm-3n, sites 6c, 16i, 24k) a 46 sites et 92 liaisons par maille ; chaque site a 4 voisins. On place sur chaque site un atome d'espèce A ou B, sans contrainte de composition. Une liaison A-A ou B-B est dite *homo*. Comme le réseau contient des pentagones, on ne peut pas les éviter toutes. Quel est leur nombre minimal h par maille, pour un arrangement périodique de période quelconque ?

On suppose tous les sites hôtes occupés. La question équivaut à chercher l'énergie fondamentale du modèle d'Ising antiferromagnétique sur ce réseau : E = J(2h − 92) par maille, soit −58 J pour h = 17. En théorie des graphes, h est la « bipartite edge frustration », ici par maille d'un réseau périodique.

## 2. État de l'art
- [C] arXiv 2604.05264 (famille A₈T₂₇Pn₁₉) : l'ordre observé dans une supermaille 2×2×2 est interprété par l'hypothèse que les liaisons hétéro y sont maximisées ; 16 liaisons Pn-Pn par supermaille, soit 2 par maille, donc 18 T-T et h = 20 (les 27 T ont 108 bouts de liaison, les 19 Pn en ont 76). L'article appuie l'optimalité par des recherches Monte-Carlo de permutations de sites, qui ne trouvent rien de mieux que l'ordre observé. C'est un appui numérique, pas une preuve.
- [C, sections abstract à transport du manuscrit déposé, la fin non lue] Owens-Baird, Wang, Wang, Chen, Lee, Donadio, Kovnir, « III-V Clathrate Semiconductors with Outstanding Hole Mobility: Cs8In27Sb19 and A8Ga27Sb19 (A = Cs, Rb) », J. Am. Chem. Soc. 2020, 142, 2031-2041, doi 10.1021/jacs.9b12351 (https://par.nsf.gov/servlets/purl/10135142). Ordre complet dans une maille 2a×2a×2a, groupe Ia-3 (216 In, 152 Sb). Le texte dit que l'ordre garde « the number of In-In and Sb-Sb bonds kept to a minimum », sans compte par maille ni preuve. Il dit aussi que seul un quadruplement de la maille primitive est nécessaire.
- [C, article de la même équipe, lecture par un agent] Chemical Science 2020, doi 10.1039/d0sc03846f (Cs8Cd18Sb28, Cs8Zn18Sb28) : même argument, qualitatif.
- [S, titre et référence seuls] Došlić et Vukičević, « Computing the bipartite edge frustration of fullerene graphs », Discrete Applied Mathematics 2007, doi 10.1016/j.dam.2006.12.003 : page de l'éditeur inaccessible le 30/12/2026. Nous ne savons donc pas s'il traite un réseau périodique, ou seulement des molécules. Leur conjecture sur les fullerènes est démontrée par Faria, Klein et Stehlík (arXiv 1203.3912 [C, résumé et introduction]) : au plus racine de 12n/5 liaisons à enlever, pour des graphes finis.
- Pour les fullerènes de nitrure de bore, la gêne due aux pentagones est étudiée (titres vus, articles non lus [S]).
- Cherché le 30/12/2026 sans trouver ce minimum : OpenAlex (6 formulations), web (2), issues GitHub (3). Zenodo n'a pas été interrogé directement (accès refusés). Ce n'est pas une affirmation de nouveauté.

## 3. Résultat
**Théorème 1 [P].** Tout arrangement périodique a au moins 17 liaisons homo par maille de 46 sites, et 17 est atteint, à la composition 1:1 (23 A et 23 B par maille), avec une maille 4 fois plus grande.

Le comptage simple des pentagones ne donne que 16 : il y a 48 pentagones par maille, chacun a au moins une liaison homo, et une liaison est dans au plus 3 pentagones. Le théorème dit que 16 est impossible.

**Corollaire [P].** Un clathrate de type I à deux espèces a au plus 75 liaisons hétéro sur 92. 

## 4. Preuve de la borne
Types de liaisons par maille : ii (8), ik (48), kk (12), ck (24). Les pentagones sont de deux sortes, 24 de chaque par maille :
- **pentagone D** (i, i, k, k, k) : 4 liaisons ik et 1 liaison kk ;
- **pentagone T** (c, i, i, k, k) : 1 liaison ii, 2 liaisons ik (une à chaque bout de ii), 2 liaisons ck.

Faits d'incidence, vérifiés sur les 92 liaisons par `verif.py` :
(F1) chaque liaison ik est dans 2 pentagones D et 1 pentagone T ; chaque kk dans 2 D ; chaque ck dans 2 T ; chaque ii dans 3 T.
(F2) Un site i a une liaison ii et trois liaisons ik. Deux liaisons ik d'un même site i sont ensemble dans exactement un pentagone D.
Donc les 24 pentagones T se répartissent par trois autour des 8 liaisons ii, et autour d'une liaison ii les trois pentagones utilisent chacun une liaison ik de chaque bout, toutes différentes (6 en tout).

On compte les pentagones dans le réseau infini, à translation de la période près ; la preuve vaut donc aussi pour les très petites périodes.

Dans un cycle, le nombre de liaisons hétéro est pair. Un pentagone a donc un nombre impair de liaisons homo.

Soient, par maille (moyenne sur la période), I, b, d, c les nombres de liaisons homo de type ii, ik, kk, ck. h = I + b + d + c.

*Pentagones D.* Notons 1+2x_f le nombre de liaisons homo du pentagone D f (x_f = 0, 1, 2) et x la somme des x_f par maille. Par (F1), 2b + 2d = 24 + 2x, donc
(1) b + d = 12 + x.

*Sites i.* Soit n_s le nombre de liaisons ik homo au site s. Les n_s(n_s−1)/2 paires de telles liaisons donnent chacune un pentagone D qui contient les deux. Un pentagone D a deux sites i. S'il reçoit une paire, il a au moins 3 liaisons homo ; s'il en reçoit deux (une par site i), il a ses 4 liaisons ik homo, donc 5 en tout. Dans tous les cas x_f est au moins le nombre de paires reçues. Donc
(2) x ≥ Σ_s n_s(n_s−1)/2.

*Pentagones T.* Pour une liaison ii de bouts s, s', posons u = 1 si elle est homo, 0 sinon ; soit γ le nombre total de liaisons ck homo dans ses trois pentagones T (comptées avec multiplicité). Par (F1), chaque ck est dans deux pentagones T, donc I + c = Σ_ii (u + γ/2).

**Inégalité locale.** Pour chaque liaison ii,
(3) u + γ/2 + (3/4)[n_s(n_s−1)/2 + n_{s'}(n_{s'}−1)/2] ≥ 1 − (n_s + n_{s'})/4.
*Preuve.* Si u = 1, le membre de gauche est ≥ 1. Si u = 0, chaque pentagone T dont le nombre de liaisons ik homo est pair (0 ou 2) contient au moins une ck homo ; donc γ ≥ 3 − (n_s+n_{s'}). Notons m = n_s + n_{s'}. Pour m = 0, 1, 2, γ/2 ≥ (3−m)/2 ≥ 1 − m/4. Pour m = 3, un des deux sites a n ≥ 2, le terme entre crochets est ≥ 1 et 3/4 ≥ 1/4. Pour m ≥ 4, le membre de droite est ≤ 0. ∎

Sommons (3) sur les 8 liaisons ii. Chaque site i est au bout d'une seule liaison ii et chaque ik a un seul bout i, donc Σ_s n_s = b. Avec (2) :
I + c ≥ 8 − b/4 − (3/4)x.
Avec (1) : h = 12 + x + I + c ≥ 20 + x/4 − b/4, et b = 12 + x − d, donc h ≥ 17 + d/4 ≥ 17. ∎

*Cas d'égalité.* h = 17 si et seulement si les trois conditions suivantes sont vraies :
1. aucune liaison kk n'est homo ;
2. chaque pentagone, D ou T, a exactement une liaison homo ;
3. chaque liaison ii hétéro a exactement une ik homo à chaque bout.

*Preuve.* Si h = 17, toutes les inégalités utilisées sont des égalités : d = 0, et égalité dans (2) et dans (3) partout. L'égalité dans (3) n'a lieu que pour (u, n_s, n_{s'}) = (1, 0, 0) et (0, 1, 1), donc tous les n_s ≤ 1, et l'égalité dans (2) donne x = 0. Les pentagones D ont alors une seule liaison homo. Si u = 1, γ = 0 et les trois pentagones T n'ont que la liaison ii. Si u = 0, γ = 1 et les deux ik homo sont dans deux pentagones différents ; le troisième a la ck. D'où 1, 2, 3. Réciproquement, sous 1, 2, 3 : x = 0, b = 12, les ii homo n'ont aucune ik homo voisine, les 12 ik homo se répartissent par deux sur les ii hétéro, qui sont donc 6 ; I = 2, γ = 1 autour de chacune des 6, c = 3. Total 2 + 12 + 3 = 17. ∎

## 5. Arrangement à 17
`scripts/solution.json` donne un arrangement de période (1,0,1), (0,1,1), (0,0,4) (en mailles cubiques), soit 4 mailles et 184 sites : 92 A, 92 B, 34 liaisons A-A et 34 B-B, 68 = 4 × 17. `scripts/verif.py` le recompte depuis les coordonnées cristallographiques, sans dépendance.

[Calculé] `scripts/exhaustif.py 5` parcourt toutes les supermailles de 1 à 5 mailles avec la caractérisation de l'égalité (solveur SAT, sorties non certifiées, `exhaustif.txt`) : aucune solution pour 1, 2, 3 et 5 mailles ; à 4 mailles, quatre réseaux de périodes conviennent, toujours à la composition 1:1. La relecture trouve aussi zéro solution à 6 et 7 mailles, et aucune pour la supermaille 2×2×2.

[Calculé, relecture] Une borne exacte par matrice de transfert, qui n'utilise pas la preuve, donne au moins 17 pour toutes les supermailles de 1 à 3 mailles et pour 28 des 35 supermailles de 4 mailles. Des recuits jusqu'à 256 mailles ne descendent jamais sous 17.

## 6. Composition réelle : 27 T et 19 Pn par maille
Deux énoncés distincts. Notons P le nombre d'atomes Pn par maille. Comme chaque site a 4 voisins, h = 2 (Pn-Pn) + 92 − 4P ; à P = 19, h = 2 (Pn-Pn) + 16.

**Théorème 2, tout le cristal [P, par calcul exact].** Pour tout arrangement périodique, de période quelconque,
h + P ≥ 39 et h + (13/10) P ≥ 44,7 par maille.
En particulier, à la composition moyenne 27:19, **h ≥ 20 et il y a au moins 2 liaisons Pn-Pn par maille**. Cette valeur est atteinte par un arrangement 2×2×2 explicite (`ordre-222.json` : 152 Pn, 16 Pn-Pn, 144 T-T), et c'est aussi le compte publié pour l'ordre observé [C, arXiv 2604.05264]. Si l'on admet ce compte et l'occupation complète des sites, l'ordre observé a donc le plus petit nombre possible de liaisons homo à cette composition. On ne dit pas qu'il est le seul, ni que notre arrangement est le même que lui (non vérifié). Notre arrangement est invariant par la translation (1,1,1), sa période primitive est donc de 4 mailles.

*Preuve.* On fixe un amas de 88 sites et 136 liaisons du réseau infini, autour d'une cage à 14 faces. Chaque site v de l'amas porte un poids a_v, chaque liaison e un poids b_e (tous positifs ou nuls, rationnels ; `poids-mu1.json` et `poids-mu1.3.json` contiennent ces poids multipliés par un dénominateur commun D). Pour un coloriage, soit f la somme des a_v sur les sites Pn et des b_e sur les liaisons homo de l'amas.
(a) Les b_e ont pour somme 8, 48, 12, 24 sur les types ii, ik, kk, ck ; les a_v ont pour somme 6μ, 16μ, 24μ sur les types c, i, k.
(b) Les 48 symétries de Pm-3n (modulo les translations de maille) agissent transitivement sur chaque type de site et de liaison.
(c) Le minimum de f sur les 2^88 coloriages de l'amas vaut exactement 20 + 19μ, pour μ = 1 et μ = 13/10.
Pour un arrangement périodique de n mailles, on ajoute les valeurs de f sur les 48n images de l'amas. Par (a) et (b), chaque liaison homo est comptée avec le poids total 48 et chaque Pn avec 48μ. La somme vaut donc 48n (h + μP), et par (c) elle est au moins 48n (20 + 19μ). ∎
Les points (a), (b), (c) sont vérifiés par `verif_cristal.py` en une seconde, en entiers et sans dépendance ; (c) par élimination des variables l'une après l'autre, qui est exhaustive.

**Théorème 3, une seule maille répétée [P, par calcul exact].** Si la période est la maille cubique elle-même (46 sites), le minimum à 27:19 est **h = 22**, soit 3 liaisons Pn-Pn, et non 20. `maille_unique.py` le calcule pour chaque P par programmation dynamique exhaustive : 20 pour P de 20 à 26, 22 pour P = 18, 19, 27, 28. Une maille plus grande est donc nécessaire pour atteindre 20 à 27:19, ce qui est compatible avec la surstructure observée, sans l'expliquer. [Calculé, relecture] Il faut au moins 4 mailles.

## 7. Portée
- Résultat de comptage : il ne dit rien des énergies réelles (tailles, charges, liaisons A-A et B-B inégales).
- L'écart entre 17 et 20 vient de la composition imposée. La période 2×2×2 observée ne permet d'ailleurs pas 17, même à composition libre (calculé).
- Le théorème 2 vaut pour la composition moyenne : la répartition des Pn entre les mailles est libre.

## 8. Dépendances et point fragile
La preuve du théorème 1 ne dépend que de l'incidence du réseau (F1, F2), vérifiée par programme depuis des coordonnées x(i) = 0,1837, y(k) = 0,3077, z(k) = 0,1173 (valeurs usuelles [S] ; seul le graphe compte, et la relecture l'a reconstruit sans elles, comme dual de Voronoï de la structure A15). Point le plus fragile : l'antériorité, sous le nom « bipartite edge frustration » ou dans la littérature des clathrates III-V. L'article de Došlić et Vukičević n'a pas pu être lu. Les théorèmes 2 et 3 dépendent en plus des fichiers de poids et de l'exactitude des programmes d'élimination ; la relecture a retrouvé les mêmes minima par deux autres méthodes. Ce qui ferait changer d'avis : un arrangement à moins de 17, ou à moins de 20 pour 27:19.

Relecture séparée (`relecture2/RAPPORT.md`) : cas d'égalité, théorèmes 2 et 3 refaits avec d'autres programmes, aucune erreur mathématique ; corrections de rédaction appliquées.

## 9. Suite
Tous les arrangements à 20 pour 27:19 ; même question pour les clathrates de type II et H.
