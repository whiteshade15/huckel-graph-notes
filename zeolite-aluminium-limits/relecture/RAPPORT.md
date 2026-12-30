# Relecture adverse de note.md (30/12/2026)
**Verdict : les mathématiques tiennent.** Aucun contre-exemple. Publiable après les corrections A1 à A5 ; les corrections B sont conseillées.

## Vérifié avec mes propres programmes (aucun import de verif.py)
- `controle.py` : 32 fichiers sur 32. Symétries, orbites, sommes de poids, maximum de chaque amas (autre algorithme), arrangements. Aucun cycle de 5 n'a de corde, BEA compris.
- `mailles.py` : optimum exact sans certificat sur 1 à 6 supermailles par cas. Jamais au-dessus du maximum annoncé, et atteint dans tous les cas sauf BEA règle L (26,5 au mieux dans mes mailles, pour 80/3 ; l'arrangement 1×1×3 du fichier est valide).
- Identité des réseaux : suites de coordination jusqu'au rang 12 contre OEIS (`oeis.json`), identiques pour les 25 noms du dossier et pour DDR, **HEU compris**. Tailles d'orbites et anneaux de 5 : voir `controle-sortie.txt`. Les réseaux tirés de RASPA2 ont été reconstruits avec gemmi : mêmes suites, mêmes nombres d'anneaux.
- Lemme et proposition 2 : corrects, y compris hors du cas périodique. Les nombres des deux tableaux et de sortie-attendue.txt concordent. Conversions R vers Al exactes.
- Section 5 : toutes les bornes basses retrouvées (`section5*-sortie.txt`) ; bornes hautes de la règle L retrouvées par relaxation linéaire (19,2 ; 14,5 ; 39,2 ; 39,2).
- Bikitaïte : au moins 4 anneaux sur 8 dans 7 supermailles. Mazzite : au moins 2 sur 12 en 1×1×1 et 1×1×2.

## A. Erreurs à corriger
1. **ISV et ITQ-7 sont le même réseau** (ITQ-7 est le matériau, ISV son code ; mêmes suites jusqu'au rang 20). Il y a 23 réseaux distincts sous la règle T, pas 24 (ETAT.md). Fusionner les lignes. Donner les codes : ITQ-1 = MWW, ITQ-3 = ITE, ITQ-12 = ITW.
2. **Section 6, « 18 viennent de RASPA2 » est faux.** Fichiers RASPA2 : 21 noms pour le théorème 1 (20 réseaux distincts, BEA compris), plus DDR en section 5. RCSR : BIK, YUG, CAS. HEU à part.
3. **Yugawaralite (cas à la main) :** un anneau de 5 contient trois sites d'une orbite et deux de l'autre, pas deux et deux. Écrire : « on y choisit deux sites de chaque orbite ». La borne reste juste.
4. **Heulandite (cas à la main) :** seuls 16 des 24 anneaux par maille touchent les 5 orbites. Écrire « il existe un anneau de 5 qui… ». Préciser aussi que les trois cas à la main ne donnent que la borne haute ; l'égalité vient des arrangements des fichiers.
5. **Formules types mal assurées.**
   - Heulandite « 7 » : Armbruster et Gunter (2001) donnent (Na,K)Ca4[Al9Si27O72]·24H2O, soit 9 Al, au-dessus de 8. Un rapport USGS de 1982 donne Al8. Vérifier le 7.
   - Mazzite « 10 » : le rapport USGS donne Al9Si27 (exactement le maximum) et la mazzite-Na est Na8(Si28Al8)O72·30H2O (8 Al, sous le maximum). « Dépasse par sa formule même » ne vaut donc que pour la formule à 10 Al. Ne pas appuyer la conclusion sur la mazzite.

## B. Améliorations
1. « La règle T n'est donc pas générale » : la déduction est juste mais conditionnelle ; écrire « ne serait donc pas générale ». La règle L est bien nécessaire : avec les seuls anneaux de 5, on peut loger 4 Al dans la bikitaïte et 12 dans la mazzite.
2. Argument plus fort pour la bikitaïte, démontrable à la main. Kocman et al. (Am. Mineral. 59, 1974, 71) placent l'Al seulement dans T1 et T3 (0,5 chacun), T2 = Si. T1 et T3 forment l'orbite de 8 ; chaque site y a 3 voisins, et chaque anneau de 5 en contient 4 à la suite. Avec 4 Al sur 8 et la règle L, chaque liaison interne porte exactement un Al (3·4 = 12 liaisons), donc **les 8 anneaux de 5 ont tous deux Al** (`bikitaite.py`). Article lu par résumé automatique : à relire avant de citer.
3. La yugawaralite dépasse aussi un peu (4,2 contre 4) et n'est pas citée dans le texte. L'écart est de l'ordre de l'arrondi de R (R = 0,75 donne 4).
4. Proposition 2 : rappeler ce qui est prouvé (au moins 1 anneau par maille pour la bikitaïte et la mazzite) à côté du 4 et du 2 seulement calculés sur quelques mailles.
5. L'article de 1995 s'intitule « … Part II ». Citer la partie I (doi 10.1016/0144-2449(95)00067-G), non lue. Kato et al. 2003 (doi 10.1021/jp022227h) nomment la règle « 2Al/5-ring avoidance rule » : bon mot-clé pour l'antériorité.
6. HEU : remplacer la réserve [S] par le contrôle OEIS (A008116 à A008120).
7. « Les autres anneaux n'ajoutent aucune contrainte » : dire pourquoi (la règle T ne parle que des anneaux de 5 ; pour les autres, y compris les anneaux de 3 de MEI, la règle L suffit).
8. MOR règle L : 56/3 = 18,67, pas 18,66.

## Non vérifié
- Bornes hautes de la règle T pour BEA (13,6) et DDR (23,84) : ma relaxation ne donne que 14 et 25,5.
- Mazzite 2×1×1 : optimum non fermé.
- Texte complet de Takaishi et al. et valeurs de Passaglia et Sheppard : non lus. iza-structure.org, iza-online.org et rruff.info sont bloqués.
- Identité des réseaux : suites de coordination égales, pas une preuve d'isomorphisme.
