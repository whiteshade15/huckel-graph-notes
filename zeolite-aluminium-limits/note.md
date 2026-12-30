# Combien d'aluminium peut contenir une zéolithe, au maximum ?
Cyrus White (whiteshade15), 30 décembre 2026.
Statuts : [P] prouvé ici, au besoin par calcul exact ; [C] cité et lu ; [S] supposé, ou source lue en partie ; [Calculé] sortie d'un programme sans certificat.

> **Réserves.** Nous n'affirmons pas que ce résultat est nouveau. L'article de Takaishi, Kato et Itabashi (1995), qui propose la règle étudiée ici, n'a été lu qu'en résumé. Ce résumé dit que la règle donne les bons maximums d'aluminium pour la ferriérite « et d'autres » : nos valeurs peuvent donc en partie s'y trouver déjà. Les compositions observées viennent d'un article de synthèse lu en partie seulement. Textes et programmes ont été produits avec l'aide d'une IA ; aucun spécialiste ne les a relus.

## 1. Question
La charpente d'une zéolithe est un réseau où chaque site T (Si ou Al) a 4 voisins. Deux règles limitent l'aluminium :
- **règle L** (Löwenstein) : deux Al ne sont jamais voisins ;
- **règle T** (Takaishi, Kato, Itabashi) : en plus, un anneau de 5 sites contient au plus un Al.

Pour un réseau donné, quelle est la plus grande proportion d'Al permise, dans un cristal infini, quelle que soit la façon de ranger les atomes ? Autrement dit : quelle est la densité maximale d'un ensemble de sites sans paire interdite ?

« Anneau de 5 » veut dire ici cycle de 5 sites. Dans les réseaux étudiés, aucun de ces cycles n'a de corde. La règle T ne parle que d'eux : pour les autres anneaux, seule la règle L s'applique.

## 2. État de l'art
- [S, résumé seul] Takaishi, Kato, Itabashi, Zeolites 15 (1995) 21-32, doi 10.1016/0144-2449(94)00015-K : règle T énoncée pour la mordénite Na8Al8Si40O96, puis appliquée à la ferriérite « et d'autres ». Le résumé annonce aussi une discussion des limites de la règle. L'article est une « Part II » ; la partie I (doi 10.1016/0144-2449(95)00067-G) n'a pas été lue.
- [S, tableau 1 lu, reste en résumé automatique] Passaglia et Sheppard, « The crystal chemistry of zeolites », 2001 : compositions observées.
- [C] Fiche « Bikitaite » du site iza-online.org : formule Li[AlSi2O6]·H2O ; la charpente contient de 2,01 à 2,13 Al pour 6 sites.
- Cherché le 30/12/2026, sans trouver ce calcul : OpenAlex (5 formulations), web (3), tickets GitHub (2).

## 3. Résultats
**Théorème 1 [P, par calcul exact].** Les maximums par maille sont ceux du tableau. Ils valent pour tout le cristal, périodique ou non (densité supérieure sur de grandes boules), et sont atteints par un arrangement périodique explicite.

Règle T :

| Réseau | Al max / sites | Si/Al minimal | | Réseau | Al max / sites | Si/Al minimal |
|---|---|---|---|---|---|---|
| MOR (mordénite) | 8 / 48 | 5 | | CON | 14 / 56 | 3 |
| FER (ferriérite) | 7 / 36 | 4,14 | | DON | 16 / 64 | 3 |
| MFI (ZSM-5) | 20 / 96 | 3,8 | | ISV | 16 / 64 | 3 |
| MEL (ZSM-11) | 20 / 96 | 3,8 | | ITE (ITQ-3) | 14 / 64 | 3,57 |
| HEU (heulandite) | 8 / 36 | 3,5 | | ITW (ITQ-12) | 8 / 24 | 2 |
| YUG (yugawaralite) | 4 / 16 | 3 | | MWW (ITQ-1) | 16,5 / 72 | 3,36 |
| BIK (bikitaïte) | 3 / 12 | 3 | | MEI | 12 / 34 | 1,83 |
| MAZ (mazzite) | 9 / 36 | 3 | | MFS | 8 / 36 | 3,5 |
| BOG | 24 / 96 | 3 | | MTW | 16 / 56 | 2,5 |
| CAS | 6 / 24 | 3 | | SFF | 7 / 32 | 3,57 |
| CFI | 8 / 32 | 3 | | TON | 6 / 24 | 3 |
| STF | 4 / 16 | 3 | | | | |

Cela fait 23 réseaux. Le réseau ISV est aussi celui du matériau ITQ-7 ; les fichiers le contiennent sous ces deux noms, tirés de deux structures.

Règle L seule : BEA 80/3 sur 64, BIK 5/12, BOG 40/96, CAS 10/24, CON 24/56, HEU 16/36, MTW 24/56, TON 10/24.

**Proposition 2 [P].** Sous la règle L, si un arrangement a x Al par maille et si M est le maximum de la règle T, alors au moins x − M anneaux de 5 par maille contiennent deux Al. *Preuve.* Sous la règle L, un anneau de 5 contient au plus deux Al. Retirer un Al de chaque anneau qui en contient deux donne un arrangement qui respecte la règle T. ∎

**Ce que cela dit des minéraux.** Notons R = Si/(Si+Al). Les valeurs observées sont [S] (Passaglia et Sheppard, 2001).

| Minéral | Une formule type, Al par maille | Al le plus élevé cité | Maximum de la règle T |
|---|---|---|---|
| mordénite | 8 | R = 0,80, soit 9,6 | 8 |
| yugawaralite | 4 | R = 0,74, soit environ 4,2 | 4 |
| ferriérite | 6 | R = 0,78, soit environ 7,9 | 7 |
| heulandite | 7 | R = 0,73, soit environ 9,7 | 8 |
| mazzite | 10 | 10,1 | 9 |
| bikitaïte | 4 | environ 4,3 | 3 |

- La formule Na8Al8Si40O96 de la mordénite atteint exactement le maximum permis. La yugawaralite est à la limite aussi ; son écart de 0,2 est de l'ordre de l'arrondi.
- La bikitaïte, à 4 Al par maille, dépasse le maximum de 3. Si cette formule et la règle L sont exactes, elle a au moins un anneau de 5 par maille avec deux Al (proposition 2), et la règle T ne serait donc pas générale. La règle L est nécessaire à cet argument.
- La mazzite n'est pas un argument solide : selon la source, sa formule porte 8, 9 ou 10 Al par maille [S], pour un maximum de 9. De même pour l'heulandite, de 7 à 9 Al selon la source [S], pour un maximum de 8.
- Pour la mordénite, la ferriérite et l'heulandite, les échantillons les plus riches cités dépassent aussi le maximum. La conclusion est plus faible ici : ce sont des valeurs lues dans un résumé automatique, et une analyse chimique peut inclure de l'Al hors charpente ou des impuretés.
- [Calculé] À la composition observée et sous la règle L, au moins 4 des 8 anneaux de 5 par maille de la bikitaïte contiennent deux Al (mailles 1×1×1, 2×1×1 et 1×2×2), et au moins 2 des 12 dans la mazzite (1×1×1 et 1×1×2).

## 4. Preuve
Soit G le groupe des symétries du réseau, modulo les translations de maille. Fixons un amas fini de sites, avec des poids w_v ≥ 0 tels que, pour chaque orbite O de G, la somme des poids des sites de l'amas dans O vaille |O|, le nombre de sites de O par maille. Soit M le maximum de la somme des poids des Al de l'amas, sur tous les arrangements permis de l'amas.

**Lemme.** Tout arrangement permis a au plus M Al par maille en moyenne.
*Preuve.* On fait la moyenne sur toutes les images de l'amas par les symétries (g dans G, puis toutes les translations d'une grande boule). Chaque image est un arrangement permis, car une symétrie conserve voisins et anneaux ; son poids en Al est donc au plus M. Pour un site u de l'orbite O, le nombre de g qui envoient un site v de O sur la classe de u est |G|/|O|. Le site u reçoit donc en tout, sur les images, le poids |O|·|G|/|O| = |G|, sauf près du bord de la boule, dont la part tend vers 0. En divisant par |G| et par le nombre de mailles, on obtient (nombre d'Al par maille) ≤ M. ∎

Les fichiers `scripts/donnees/` donnent pour chaque cas le réseau, des symétries, l'amas, les poids et un arrangement qui atteint M. `scripts/verif.py` vérifie tout en nombres entiers et sans dépendance : chaque symétrie est un automorphisme du réseau, les orbites, les sommes de poids, le maximum M (exhaustif, par balayage de frontière), l'arrangement. Il suffit que les symétries données soient de vrais automorphismes : si leurs orbites étaient plus petites que celles du groupe complet, la preuve resterait valable avec le groupe qu'elles engendrent.

**Cas faits à la main [P, à partir du réseau].** Ils donnent la borne haute ; l'égalité vient des arrangements des fichiers.
- *Heulandite.* Il existe un anneau de 5 qui contient un site de chacune des 5 orbites, de tailles 8, 8, 8, 8 et 4. Il porte au plus un Al, donc le poids maximal est 8.
- *Yugawaralite.* Un anneau de 5 contient trois sites d'une orbite et deux de l'autre (8 et 8 par maille). On y choisit deux sites de chaque orbite. Avec le poids 4 sur ces quatre sites, le maximum est 4.
- *Mordénite.* Il existe un groupe de 6 sites, deux dans chacune des orbites de 16 et un dans chacune des orbites de 8, où deux sites quelconques sont toujours dans un même anneau de 5. Le groupe porte donc au plus un Al. Avec le poids 8 sur chaque site, le maximum est 8.

## 5. Non résolu
[Calculé] Règle T : BEA entre 13,5 et 13,6 sur 64 ; DDR entre 22,5 et 23,84 sur 120. Règle L : MOR entre 18,67 et 19,2 sur 48 ; FER entre 14,25 et 14,5 sur 36 ; MFI et MEL entre 38 et 39,2 sur 96.

## 6. Dépendances et point fragile
- Les réseaux : 20 des 24 (BEA compris) viennent des fichiers de structure du logiciel RASPA2, ainsi que DDR ; BIK, YUG et CAS viennent de la base RCSR distribuée avec pormake. HEU a été reconstruit à partir de coordonnées données de mémoire. Le relecteur a comparé les suites de coordination de tous ces réseaux, HEU compris, à celles d'OEIS jusqu'au rang 12 : elles coïncident. C'est un indice fort, pas une preuve que les réseaux sont les bons. Si un réseau est faux, sa ligne tombe.
- Point le plus fragile : l'antériorité (texte complet de 1995 non lu), puis les compositions observées.
- Ce qui ferait changer d'avis : un arrangement au-dessus d'un maximum du tableau.

## 7. Relancer
`python3 scripts/verif.py`, comparer à `scripts/sortie-attendue.txt` (une seconde). `scripts/recherche/` montre comment poids et arrangements ont été trouvés (numpy, scipy, ortools, gemmi ; chemins à adapter) ; aucune preuve n'en dépend.
