# Relecture adverse n° 2 (30/12/2026)
Programmes propres, réseau reconstruit comme dual (Delaunay) de A15 (`res2.py`). Aucun import des scripts de l'auteur ; seuls ses JSON (et sa table, pour comparaison) sont lus. **Aucune erreur mathématique trouvée.** Des corrections de rédaction sont à faire (fin du rapport).

## 1. Section 4, cas d'égalité : juste, dans les deux sens
- Preuve relue ligne par ligne. Elle repose sur l'identité exacte, par maille : h = 17 + d/4 + (3/4)(x − Σ paires) + Σ écarts de (3), tous les termes étant ≥ 0. Identité vérifiée sur 1 600 arrangements (4 supermailles, dont la maille seule).
- Cas locaux énumérés : voisinage de 11 sites de chaque ii (2^11 coloriages) et chaque pentagone D (2^5). Égalité dans (3) seulement pour (u, γ, n, n') = (1,0,0,0) et (0,1,1,1). C'est ce qu'utilise la preuve ; « h = 17 ⇒ 1, 2, 3 » est donc établi.
- Réciproque : toutes les solutions SAT des trois conditions ont h = 17. Sur la supermaille de la section 5, énumération complète : 8 solutions, toutes 92:92.
- Recuits : 552 états finaux, 19 à h = 68 (7 distincts), aucun désaccord entre « conditions » et « h = 17 ».
- La condition 3 n'est pas redondante : 1 et 2 seules admettent 17,5 (2×2×2) et 18 par maille.
- `solution.json` : 92/92, 34 + 34, h = 68, trois conditions vraies.
- Supermailles avec solution : 0 pour n = 1, 2, 3, 5, 6, 7 ; 4 pour n = 4 ; 22 pour n = 8 ; 2×2×2 impossible. Conforme à la note.
- Non conclu : CP-SAT « h ≤ 68 et conditions violées » (UNKNOWN en 55 s). La preuve n'en dépend pas.

## 2. Théorème 2 : juste
- 48 symétries retrouvées. En sommant réellement les images de l'amas, chaque site reçoit 48μ et chaque liaison 48, pour les deux fichiers. Sommes par type exactes.
- Petites périodes : le coloriage est relevé au réseau infini, l'amas ne se replie donc jamais. Stabilisateurs : 48/(taille de l'orbite), même facteur pour tout le type. Argument correct.
- Minimum de f par programmation dynamique par front (`front.cpp`, C++, largeur 13) et par CP-SAT (OPTIMAL) : 624/16 = 39 et 7152/160 = 44,7. Trois méthodes concordent.
- `ordre-222.json` : 152 Pn (19 dans chaque maille), 16 Pn-Pn, 144 T-T, h = 20.
- Recuits : 22 supermailles distinctes (2 à 27 mailles), 3 objectifs chacune, aucune violation. 20 est atteint sur 2×2×2 et sur la maille centrée de 4.
- **Précision utile** : `ordre-222.json` est invariant par la translation (1,1,1). Sa vraie période est donc de 4 mailles, pas 8.
- Complément : min(h + P) > 39 sur les 7 supermailles de 2 mailles et sur 8 des 13 de 3 mailles, qui couvrent les trois classes par symétrie. À 27:19, h = 20 demande donc au moins 4 mailles, et 4 suffisent (`petit.log`, calcul interrompu avant les 5 dernières, équivalentes).

## 3. Théorème 3 : juste
- Table pour P = 0 à 46 par `front.cpp` : identique à celle de l'auteur.
- P = 19 et au plus 2 Pn-Pn : UNSAT, preuve DRAT (`p19.cnf`, `p19.drat.gz`) acceptée par mon vérificateur RUP (`rup.cpp`). Avec 3 : SAT.
- Troisième voie : au plus 2 Pn-Pn impliquerait un ensemble indépendant de 17 sites. Il y en a 32 ; toutes les extensions à 19 sites ont au moins 3 Pn-Pn.

## Corrections proposées (rédaction)
1. §6, preuve : « certains nuls ou positifs » → « tous positifs ou nuls ». Ajouter que les JSON contiennent les poids multipliés par D (16 et 160).
2. §6 : « arrangement 2×2×2 explicite » → « arrangement explicite de période 2×2×2 centrée (4 mailles par période primitive) ». Dire que son identité avec l'ordre observé n'est pas vérifiée : seuls les comptes coïncident.
3. §6 : « L'ordre observé a donc le plus petit nombre possible » dépend d'un compte cité [C]. Écrire « Si l'on admet ce compte et l'occupation complète des sites, l'ordre observé a… ».
4. §6, th. 3 : « Une maille plus grande est donc nécessaire » est juste. « va dans le sens de la surstructure » est une interprétation : ajouter « compatible avec, sans l'expliquer ».
5. Légende : le statut [Calculé] est utilisé (§5, §7) sans être défini.
6. §8 : ne parle que du théorème 1. Le théorème 2 dépend aussi du groupe et des deux fichiers de poids ; ajouter comme réfutation possible « moins de 20 à 27:19 ».
7. §8 cite « l'article de Došlić et Vukičević », noms absents du §2 : les y mettre à côté du doi. (§8 a été modifié pendant cette relecture.)
8. `ETAT.md` dit encore (b) « ouvert » et l'équivalence « non relue » : à mettre à jour.

## Non vérifié
Contenu d'arXiv 2604.05264 (dont les 16 Pn-Pn), auteurs et contenu du doi, recherche d'antériorité ; borne par matrice de transfert (28 sur 35) et recuits jusqu'à 256 mailles de la première relecture ; `recherche-des-poids/` non relu (inutile à la preuve).

Les scripts Python attendent les binaires C++ (`front`, `sa`, `indep`, `rup`) et des fichiers intermédiaires dans le dossier temporaire de session (variable `SC`) : à adapter pour rejouer.
