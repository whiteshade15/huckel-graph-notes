# Cages d'ADN : 13 types de liaison pour le dodécaèdre, 39 pour la cage à 60 sommets

Cyrus White (whiteshade15), 30 décembre 2026. Trouvé et écrit avec l’aide d’un système d’IA (Claude). Non relu par un spécialiste. Statuts : [P] prouvé ici, [C] source lue, [S] non vérifié.

## 1. Question
Modèle des tuiles flexibles (Ellis-Monaghan et coauteurs ; définitions reprises d'Almodóvar et al., arXiv 2108.00035). Une molécule d'ADN à plusieurs bras est une *tuile* : la liste des bouts cohésifs de ses bras, notés a, â, b, b̂… ; a se colle à â seulement. Un ensemble de tuiles (*pot*), chacune disponible à volonté, *réalise* un graphe si on peut placer une tuile sur chaque sommet, chaque arête joignant un bout et son complémentaire. Boucles et arêtes doubles sont permises dans ce qui se forme.

*Scénario 3* : le pot réalise G, aucun graphe plus petit, et aucun graphe de même taille non isomorphe à G. B₃(G) = nombre minimal de types de liaison (a/â compte pour un), T₃(G) = nombre minimal de tuiles.

Pour le dodécaèdre, Almodóvar et al. donnent T₃ = 20 et B₃ ≥ 10 [C, figure 13]. Aucune valeur exacte trouvée (section 5).

## 2. Résultat
**Théorème [P].** B₃(dodécaèdre) = 13. De plus [P, par ordinateur], il y a exactement 14 étiquetages optimaux, à symétrie près (120 isométries, réflexions comprises), au renommage des étiquettes et à l'échange a↔â près ; 28 si l'on n'autorise que les rotations. Tous emploient 20 tuiles : chacun atteint donc aussi T₃.

Un pot optimal (sommets de `networkx.dodecahedral_graph`, « s→t » : bout a en s, â en t) :

a : 0→1, 0→10 ; b : 0→19, 3→19 ; c : 1→2, 1→8 ; d : 2→3, 2→6 ; e : 3→4, 5→4, 17→4 ; f : 5→6, 5→15 ; g : 6→7, 8→7 ; h : 7→14, 13→14, 15→14 ; i : 8→9, 10→9, 13→9 ; j : 10→11, 12→11 ; k : 11→18, 17→18, 19→18 ; l : 12→13, 12→16 ; m : 15→16, 17→16.

## 3. Minoration : 12 types ne suffisent pas
Les étapes (i) et (ii) sont l'argument de Baek et al. (arXiv 2502.03716, prop. 2.1 et th. 2.1) appliqué au dodécaèdre ; seule l'étape (iii) est propre à cette note.

**(i) Une étiquette = une étoile.** Si deux arêtes disjointes u→v et x→y ont la même étiquette, on peut les recoller en u→y, x→v. Aucun de ces échanges ne redonne le dodécaèdre (vérifié sur toutes les paires, `dodeca_preuve.py`). Si v = x, le recollage donne une boucle. Donc deux arêtes de même étiquette partent d'un même sommet ou arrivent à un même sommet ; avec trois arêtes ou plus, deux à deux incidentes, on a une étoile ou un triangle, et le dodécaèdre n'a pas de triangle. Chaque étiquette a donc un *centre*, commun à toutes ses arêtes.

**(ii) Au moins 12 centres.** Les centres rencontrent toutes les arêtes, donc les autres sommets forment un ensemble indépendant. Le dodécaèdre n'en a pas de taille 9 (vérifié). Avec 12 étiquettes ou moins, il y a donc exactement 12 centres, une étiquette par centre, et un ensemble indépendant I de 8 sommets.

**(iii) Doublement d'un tétraèdre.** Il y a 5 ensembles indépendants de taille 8 : les 8 sommets d'un cube inscrit. Chacun des 12 autres sommets c a exactement deux voisins dans I, et ces deux voisins sont les extrémités d'une arête du cube ; toute arête du cube est obtenue une fois (vérifié). Une arête entre c et I porte l'étiquette de centre c, car son autre bout n'est pas un centre. Colorions les sommets du cube en noir et blanc, deux voisins étant de couleurs différentes. Prenons chaque tuile de centre une fois, chaque tuile noire deux fois, aucune tuile blanche. Cela fait 12 + 8 = 20 tuiles. Pour l'étiquette du centre c, les deux arêtes vers I demandaient un sommet noir et un blanc ; elles trouvent maintenant deux copies du noir. Les arêtes entre centres ne changent pas. Tout se colle donc.
Le graphe obtenu a 20 sommets. Les deux copies d'un sommet noir ont les mêmes trois voisins, donc il contient un cycle de longueur 4. Le dodécaèdre n'en a pas. S'il n'était pas connexe, une composante aurait moins de 20 sommets, ce qui est interdit aussi. Le pot viole le scénario 3, quelles que soient les orientations des arêtes entre centres. ∎

## 4. Majoration : 13 types suffisent
Pot de la section 2. Soit r_v le nombre d'exemplaires de la tuile du sommet v dans un assemblage de N tuiles, N ≤ 20. Notons x₃, x₆, x₈, x₁₀, x₁₃, x₁₅, x₁₇ les nombres des 7 sommets qui ne sont pas des centres. L'équilibre des 13 étiquettes donne (r₁₈ ne sert pas)

- r₂ = (x₃+x₆)/2, r₅ = (x₆+x₁₅)/2, r₇ = (x₆+x₈)/2, r₁₆ = (x₁₅+x₁₇)/2,
- r₁ = (x₃+x₆+2x₈)/4, r₀ = (x₃+x₆+2x₈+4x₁₀)/8, r₁₂ = (2x₁₃+x₁₅+x₁₇)/4, r₁₁ = (4x₁₀+2x₁₃+x₁₅+x₁₇)/8,
- r₉ = (x₈+x₁₀+x₁₃)/3, r₄ = (2x₃+x₆+x₁₅+2x₁₇)/6, r₁₄ = (x₆+x₈+2x₁₃+2x₁₅)/6, r₁₉ = (9x₃+x₆+2x₈+4x₁₀)/16,
- 24N = 71x₃ + 79x₆ + 70x₈ + 68x₁₀ + 60x₁₃ + 70x₁₅ + 62x₁₇ ≤ 480.

Tous ces nombres sont entiers. La première ligne montre que x₃, x₆, x₈, x₁₅, x₁₇ ont la même parité.

**Impairs.** Tous égaux à 1, ils coûtent 352. Passer l'un à 3 coûte au moins 140 de plus (trop), sauf x₁₇ : total 476, donc x₁₀ = x₁₃ = 0 et r₉ = 1/3, impossible. Tous égaux à 1 : r₀ et r₁₂ entiers imposent x₁₀ et x₁₃ impairs, donc 24N ≥ 480, avec égalité seulement si tout vaut 1.

**Tous nuls.** r₁₉ : 4 | x₁₀ ; r₁₄ : 3 | x₁₃ ; puis r₁₁ : 4 | x₁₃. Donc 12 | x₁₃, et x₁₃ = 0 (12·60 > 480). Alors r₉ : 3 | x₁₀, donc 12 | x₁₀ et x₁₀ = 0 : assemblage vide.

**Pairs, non tous nuls.** Posons x = 2y pour ces cinq-là. Coûts : 142y₃ + 158y₆ + 140y₈ + 140y₁₅ + 124y₁₇ + 68x₁₀ + 60x₁₃ ≤ 480. Conditions : y₃ ≡ y₆ (mod 2) par r₁ ; 2y₃+y₆+y₁₅+2y₁₇ ≡ 0 (mod 3) par r₄ ; 9y₃+y₆+2y₈+2x₁₀ ≡ 0 (mod 8) par r₁₉ ; x₁₃+y₁₅+y₁₇ pair par r₁₂ ; 2x₁₀+x₁₃+y₁₅+y₁₇ ≡ 0 (mod 4) par r₁₁ ; y₆+y₈+x₁₃+2y₁₅ ≡ 0 (mod 3) par r₁₄ ; 2y₈+x₁₀+x₁₃ ≡ 0 (mod 3) par r₉.
- (y₃,y₆) = (1,1), coût 300 : au plus un autre y vaut 1 ; r₄ donne y₁₅ = y₁₇ = 0 ; r₁₉ donne y₈+x₁₀ ≡ 3 (mod 4), trop cher.
- (2,0), coût 284 : r₄ impose y₁₇ = 1, puis r₁₉ impose x₁₀ ≥ 3, trop cher. (0,2), coût 316 : r₄ impose y₁₅ = 1, puis x₁₀ ≥ 3, trop cher.
- (0,0) : r₄ donne y₁₅ ≡ y₁₇ (mod 3) et r₁₉ donne x₁₀ ≡ −y₈ (mod 4).
  - (y₁₅,y₁₇) = (0,0) : y₈ = 1 donne x₁₀ = 3, puis x₁₃ ≡ 1 par r₉ et ≡ 2 par r₁₄ (mod 3) ; y₈ = 2 donne x₁₀ = 2, x₁₃ ≤ 1, donc x₁₃ = 0 par r₉, contredit par r₁₄ ; y₈ = 3 donne x₁₀ ≥ 1, trop cher.
  - (1,1) : y₈ = 0 donne x₁₀ = 0, x₁₃ ∈ {0, 3} par r₉, x₁₃ = 0 par r₁₂, contredit par r₁₁ ; y₈ = 1 donne x₁₀ ≥ 3, trop cher.
  - (3,0) ou (0,3) : y₈ = 0, x₁₀ = 0, x₁₃ = 0 par r₁₄, contredit par r₁₂.
- Les autres (y₃,y₆) de même parité coûtent trop.

Donc aucun assemblage de moins de 20 tuiles, et le seul de 20 emploie chaque tuile une fois. Chaque étiquette a alors tous ses bouts identiques d'un côté sur une seule tuile : le collage est unique et donne le dodécaèdre. ∎

**Décompte des 14.** `dodeca_tous.py` teste les 579 étiquetages candidats à 13 étiquettes ou moins (un solveur entier exact pour les petites réalisations, tous les recollements à 20 sommets).

La valeur 13 sort aussi d'une méthode différente (`pot.py`) : optimisation sur toutes les classes d'arêtes possibles, avec coupes. Elle redonne les six valeurs publiées testées : tétraèdre 3, cube 5, octaèdre 4, icosaèdre 9, cuboctaèdre 8, tétraèdre tronqué 8 (`controle.txt`).

**Cage à 60 sommets (icosaèdre tronqué, forme du C60).** [P, par ordinateur] B₃ = 39. Majoration : étiquetage explicite à 39 types (`c60_39.txt`), recontrôlé avec un autre solveur (`verif_c60.py`) et par une énumération entière sans solveur (`relecture/c60_haut_verif.cpp`). Minoration : le graphe est « unswappable » et n'a pas d'ensemble indépendant de taille 25 (12 pentagones disjoints, au plus 2 sommets chacun), donc B₃ ≥ 36 par le théorème 2.1 de Baek et al. Les cas à 36, 37 et 38 types sont exclus par énumération des ensembles indépendants de taille 22 à 24, puis réfutation de chaque cas par un assemblage de moins de 60 tuiles. Deux programmes de recherche distincts, sans solveur, concluent : `relecture/c60_min.cpp` (`relecture/c60_38.txt`) et `c60_bas.sh` (`c60_bas.txt`). Le second partage avec le premier la liste des ensembles indépendants, dont il contrôle le nombre par un comptage séparé, et les 39 assemblages interdits, qu'il revérifie un par un. Un troisième programme, avec solveur, donne B₃ ≥ 38 (`c60.txt`).

**Relecture.** Un agent séparé a refait le tout sans solveur (`relecture/`) : 13, 579 candidats et 14 étiquetages pour le dodécaèdre, là aussi sans supposer que les étiquettes sont des étoiles ; 39 pour la cage à 60 sommets, où cette propriété vient de ce que le graphe est « unswappable » (`unswappable.py`). La preuve à la main de la majoration vient de lui ; elle est rédigée et revérifiée ici.

## 5. Antériorité
- [C] Almodóvar, Ellis-Monaghan, Harsy, Johnson, Sorrells, arXiv 2108.00035 (publié dans Natural Computing, 2024) : B₃ ≥ 10, T₃ = 20. Le tableau de la version publiée a été lu par un agent ; il contient encore 10 pour B₃, le signe étant illisible dans l'extraction.
- [C] Baek et al., arXiv 2502.03716 : B₃ ≥ taille d'un recouvrement minimum pour les graphes « unswappable ». Appliqué au dodécaèdre, cela donne déjà 12. Leur théorème 3.2 donne B₃ ≤ 16 (calcul du relecteur : aucun recouvrement de taille 12 à 15 n'en remplit les hypothèses). L'article ne traite pas le dodécaèdre lui-même. Notre apport est la valeur exacte 13.
- [C] Ferrari, Pasotti, Traetta, arXiv 2210.15295 : la conjecture d'Almodóvar et al. sur le cube est réfutée, avec exactement deux pots à 5 liaisons et 6 tuiles. Le programme du relecteur trouve aussi exactement deux tels pots (`relecture/cube.txt`). Rien de neuf ici.
- [C] Ashworth et al., arXiv 2408.00192 : scénario 2 du dodécaèdre réglé (T₂ = 4, 3 liaisons). Rien de neuf à y ajouter.
- [C] Merrithew et Sorrells, arXiv 2504.01968 : six polyèdres archimédiens.
- [S] Deux dépôts Zenodo (24914911 et 24913761), portant d'après leurs titres sur des solides archimédiens, ont été retirés le 18/12/2026. Nous n'avons pas pu les lire.
- Icosaèdre tronqué : aucune valeur trouvée dans les articles lus ; Merrithew et Sorrells signalent que les graphes archimédiens d'ordre supérieur à 24 n'ont pas été étudiés [C].
- Cherché aussi : OpenAlex (articles citants), Zenodo (refait le 30/12 au soir), recherche web, code et issues GitHub.

## 6. Limites
Modèle combinatoire idéal : bras parfaitement flexibles, aucune énergie, aucune erreur de collage. Le décompte des 14 et la valeur 39 pour le C60 reposent sur l'ordinateur. Le pas de 12 à 13 est court : la nouveauté est modeste.
