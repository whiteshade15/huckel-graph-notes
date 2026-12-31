# Seconde relecture : théorème 3 sans (H), et sans l'ordre 10
31 décembre 2026. Relecture faite par une IA, pas par un spécialiste.

## Verdict
**La preuve est juste dans sa structure et ses conclusions ; aucun pas n'est faux.** Plusieurs pas étaient seulement affirmés. Je les ai complétés. Version complète et autonome : `PREUVE.md`, prête à remplacer la section 6 de la note. Aucun pas n'y reste non prouvé à ma connaissance, sous les faits classiques cités au § 6.1.

Énoncé retenu : F IPR sans symétrie, ψ : F_e → F. Alors ψ renverse l'orientation, son ordre est 2 ou 6, et il donne des presque-miroirs si et seulement si cet ordre est 2.

## Pas par pas
| pas | avis | ce qui manquait ou a été ajouté |
|---|---|---|
| Cadre : suite g_k, T', un seul cycle de régions | juste | g_0, …, g_M tous différents (utilisé partout ensuite) ; bords non simples : raisonner sur les coins, pas sur les sommets |
| A, c ≤ 3 et c = 3 | juste | rien |
| A, c = 2 | juste, à compléter | η est bien une rotation, pas une réflexion ; coins distincts, car 5 est premier et T n'a pas de boucle ; R_1 a le même bord que R_0 si les coins sont les mêmes |
| B, chaque corde joint deux bords | juste | g_0 compris, ce qui sert au cas du sommet isolé |
| B, b ≥ 3 | juste, à compléter | le graphe des bords doit être pris sur toute l'orbite de η (les seules cordes de T peuvent en être une partie) ; exclure deux orbites de bords |
| B, b = 2, bords échangés | juste | rien |
| B, b = 2, bords gardés | juste, à compléter | **un bord réduit à un sommet isolé était oublié** ; exclu par (4) |
| B, mot de l'anneau, pgcd = 1 | juste, à compléter | unicité et symétrie du mot étaient affirmées ; preuve par progression de pas s |
| B, bouts (arête, triangle, roue) | juste, à compléter | reposait sur un fait cité sur les coupes de 5 ou 6 liaisons ; remplacé par un épluchage de dix lignes qui n'utilise que IPR et la rotation |
| B, ℓ0 = 7, 8, 12 − j, puis (6, 11) | juste, à compléter | le degré uniforme 4 du bord de T_0 n'était pas démontré ; cas où les deux bords de T_0 se touchent rédigé |
| B, demi-tour du tube | juste, à compléter | formule explicite du demi-tour et recollement avec f et f⁻¹ |
| C, V_i disjointes, ordre 2m, m ∈ {1, 3, 5} | juste, à compléter | le quart de tour est exclu directement ; l'ordre sur les atomes est démontré sans étudier les bouts |
| D, 1 à 3 (pôles, dix coins, tailles) | juste | rien d'important |
| D, 4 (développement) | juste, à compléter | étoilé ne suffit pas à lui seul : il faut dire que le déroulement est injectif (nombre de tours) ; et que la réflexion conserve le réseau, donc le dessin de T' |
| D, 5 (demi-tour final) | juste | prolongement au sud et accord sur E |

La position de N (sommet, pas centre d'une face de T') est correcte : un centre de triangle demande m = 3.

## Contrôles par calcul (programmes écrits pour cette relecture)
- `t1_cages.py` : sur 128A, 128B, 198A, 198B, les huit isomorphismes ont T' connexe, une corde par région, trois V_i disjointes, ordre 6, orientation renversée. Témoin à 98 atomes : ordre 2.
- `t2_tubes.py` : mots de l'anneau essayés tous pour 2 ≤ ℓ1 ≤ 6 et 2 ≤ ℓ0 ≤ 8 : un seul mot si pgcd = 1, aucun sinon, toujours symétrique. Cages (6, 11) construites pour 1 à 7 couches et les 11 positions : demi-tour toujours présent. Le cas non connexe y apparaît vraiment (34 cordes, 2 régions).
- `t3_ordre10.py` : cages du cas D construites directement depuis le réseau, sans recherche, à 110, 260, 470 et 740 atomes. Pour les 30 choix de signes non constants, toujours une symétrie. L'ordre 10 y apparaît, seulement sur ces cages symétriques.
- `t4_enquete.py` : sondage de cages symétriques ou non, IPR ou non, de 24 à 200 atomes, sans être exhaustif (arrêt au bout de 105 secondes par lancement). Aucun écart. Toute cage IPR sans symétrie vue a T' connexe, V_i disjointes et ordre 2 ou 6.

Pour `t4_enquete.py`, les enroulements viennent de `scripts/recherche.py`, utilisé comme source de cages ; toutes les vérifications sont faites par `cartes.py`.

## Deux remarques en plus
- IPR ne sert que si T' n'est pas connexe. Sans IPR, l'énoncé prouvé est : si T' est connexe, l'ordre est 2 ou 6. Le cas non connexe sans IPR reste sans preuve ; aucun exemple sans symétrie n'a été vu.
- Le sondage a vu l'ordre 6 sur des fullerènes sans symétrie **non IPR** à 104 et 110 atomes. Ils sont hors de la conjecture. Non repassés dans un autre programme.

## À changer dans la note
1. § 3 : retirer (H) et l'ordre 10 du théorème 3 ; remplacer la fin de « Lecture » (« L'hypothèse (H) est vraie… ») par : « Le théorème s'applique aux quatre cages. »
2. § 3, « Non résolu » : retirer « Le théorème 3 sans l'hypothèse (H) » et « L'ordre 10 ».
3. § 6 : remplacer par `PREUVE.md`.
4. § 8 : ajouter les faits (c) et (d) du § 6.1 (rotations et réflexions de cartes de la sphère).
5. § 9 : mentionner cette seconde relecture et retirer la phrase « elle n'a pas encore été relue ».

## Non vérifié
- Les faits classiques cités (Whitney, rotations à deux cellules fixes, cercle d'une réflexion, dual simple) sont repris sans preuve.
- `PREUVE.md` contient des passages nouveaux, surtout 6.3 (iii), (v), (viii) et 6.5 (4), que personne d'autre n'a relus. Rien n'est vérifié en Lean pour ce théorème.
- Les théorèmes 1 et 2 n'ont pas été réexaminés ; 6.6 utilise le théorème 2.
