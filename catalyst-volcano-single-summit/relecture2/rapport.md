# Relecture adverse finale (note.md et Volcano.lean)
30 décembre 2026. Relecture par IA (Claude), pas par un spécialiste humain. Scripts et sorties dans ce dossier : `e1_critere.py`/`e1.txt`, `e2_ex5.py`/`e2.txt`, `e3_multi.py`/`e3.txt`, `exemple.lean` + `lean.sh`/`lean.txt`.

## Verdict
Aucune erreur grave. Une phrase du théorème 7 est fausse telle qu'écrite (l'énoncé et la preuve du théorème sont justes). Le reste : précisions et noms à mettre à jour.

## 1. Erreurs graves
Aucune trouvée.

## 2. Erreurs mineures et correction exacte
1. **Théorème 7, « Deux sommets demandent donc que l'étape limitante change » : faux au sens de Campbell.** Contre-exemple : l'exemple 5 lui-même. L'étape 3 a le plus grand X en chacun des 301 points testés entre les deux sommets (`e2.txt`) : X_3 = 0,615 au premier sommet, 1,521 au creux, 2,169 au second. Son avance sur X_B descend à 0,0149 en t = 0,5975 sans s'annuler sur la grille. Le théorème exclut seulement une étape unique lente, toutes les autres étant à l'équilibre.
   → « Tant que cette approximation est exacte, il n'y a donc qu'un sommet : deux sommets demandent que, quelque part, plusieurs étapes contrôlent la vitesse à la fois. L'étape de plus grand X_i peut rester la même : dans l'exemple 5, c'est partout l'étape 3 (calcul en 301 points). »
2. **Théorème 4, compte des étapes.** Le cadre impose « autant d'étapes que d'espèces ». Avec Q sortes de sites c'est impossible : une seule relation donne (espèces − Q + 1) étapes (3 étapes et 4 espèces pour Langmuir-Hinshelwood non compétitif).
   → remplacer « Une route, sans étape équilibrée, un bilan par sorte de site » par « Une seule relation σ entre les étapes (donc, pour Q sortes de sites, Q − 1 étapes de moins que d'espèces), sans étape équilibrée, un bilan par sorte de site ».
   Et, dans la preuve, « Les théorèmes 1 et 3 gardent leur preuve » demande λ_q ≥ 0 ; ajouter : « (en sommant les lignes de la sorte q : λ_q Σ_{j∈q} s_j²θ_j = Σ_i X_i P_i^q, P_i^q étant le nombre de sites q consommés par l'étape i ; donc λ_q ≥ 0 si tous les X_i ≥ 0) ».
3. **Résumé anglais, « The core is checked in Lean 4 » : trop fort.** Le critère exact, l'existence et les étapes équilibrées du critère n'y sont pas.
   → « The one-summit direction, without equilibrated steps and given that steady states exist, is checked in Lean 4. » De même « has one summit » (2 fois) → « has at most one summit ».
4. **§ 5, « le sens "si" du théorème 1 ».** `Steady.optimal` suppose des multiplicateurs avec λ ≥ 0 ; le passage « tous les X_i ≥ 0 ⇒ λ > 0 » et l'existence des multiplicateurs en un état régulier ne sont pas en Lean pour un mécanisme quelconque (ils le sont dans la classe, `Single.mult`).
   → « le sens « si » du théorème 1, pour un état dont les multiplicateurs existent avec λ ≥ 0 ».
   Ajouter aux non vérifiés : « l'unicité des θ_j (seule celle de la vitesse l'est) ».
5. **Volcano.lean, commentaires périmés.** Trois commentaires (lignes 265, 304, 373) disent « Theorem 3 » pour la classe qui est maintenant celle du théorème 2 → remplacer « Theorem 3 » par « Theorem 2 » partout dans le fichier (le théorème 3 actuel, la courbure, n'y est pas).
6. **§ 3, premier point, liste incomplète.** Un effet tunnel ou un transport de matière limitant donne aussi une courbe hors du cadre.
   → « … des interactions entre adsorbats, des constantes non log-linéaires (effet tunnel par exemple), une limite de transport ou un changement de mécanisme. »
7. **Théorème 2, (i) ⇒ (ii).** « θ > 0, β > 0 et r > 0 sont libres » oublie que S est fixé.
   → ajouter « (à Σ s_jθ_j = S près, ce qui ne change pas les signes, y étant linéaire en θ) ».
8. **Exemple 5, « a deux sommets ».** Les encadrements prouvent au moins deux sommets ; « exactement deux » n'est que numérique (2 001 points). → « a **au moins deux sommets** (exactement deux dans nos calculs) ».

## 3. Vérifié
**Lean.** Le fichier compile, sans `sorry`, avec les seuls axiomes propext, Classical.choice, Quot.sound. F, R, Steady, Single et Mult disent ce que dit la note. Lean est même plus général : la relation Σσ_i(a_i − b_i) = 0 n'y est pas demandée. L'indexation commune étapes/espèces est sans perte de généralité (bijection). `rate_unique` et `log_rate_concave` ne supposent ni existence cachée ni choix particulier de l'état : l'hypothèse « un état existe pour chaque x de I » est visible.
**Classe non vide (prouvé en Lean, `exemple.lean`).** (a) * → A → *, constantes e^x et e^{−x} : `Single` et `Steady` pour tout x, r = 1/(e^x + e^{−x}), un vrai volcan, et `log_rate_concave` s'y applique. (b) 2* ⇌ 2A, A ⇌ *, σ = (1, 2), réversible, θ = (1, 1), r = 1.
**Théorème 2, pas à pas.** (a) coefficient de det(MP) non nul : juste. (b) W ouvert, convexe, hyperplan : juste, y compris une seule étape active ; un point de W sur l'hyperplan peut être pris ≠ 0 car W est ouvert et l'hyperplan de dimension ≥ 1. (c) borne et passage à la limite : juste. Existence (point permis, compacité, multiplicateurs), k' actifs nuls, unicité, matrice monomiale, inhibiteurs : justes. Test : 7 972 mécanismes à 3 espèces, dont 3 618 avec étape équilibrée et 706 dans la classe, critère exact en fractions contre résolution directe de (1) : 0 désaccord.
**Théorème 3.** Refait à la main ; en t = 27/20 (exemple 5) courbure numérique 0,36209339, formule 0,36209339 ; descripteur construit de la seconde conséquence : pente 0, courbure 2,71971875 des deux côtés.
**Théorème 4.** Étape consommant deux sortes de sites, connexité (la restriction de σ à un morceau serait une seconde relation), existence, unicité : justes. Test : 59 mécanismes de la classe à deux sortes de sites, 5 000 états chacun, aucun X_i ni λ_q négatif. Hors classe, sur 15 290 mécanismes (300 états chacun), jamais tous les X_i > 0 avec un λ_q < 0, comme l'identité du point 2 l'impose.
**Lemme des exemples 5 et 6.** Juste, y compris k'_3 = 0 et une pente nulle.
**Théorème 7 (énoncé).** Juste ; 4 000 mécanismes, plus grande dérivée seconde discrète 4,3·10⁻¹⁴ (arrondi).
**Exemples, recalcul indépendant.** Exemple 5 : t = 0,1696 (r = 0,5297), creux t = 1,3529 (r = 0,04103), t = 2,4252 (r = 0,2538), écart 10,64 ; X_A = −1,98461 en t = 1,35. Exemple 6 : rapport des températures 4,483. Conforme à la note.
**verif.py.** Relancé (4 s) : sortie identique à `verif.txt`. 59 et 76 points, deux sommets et un creux dans chaque exemple : conforme à la note. Les nombres 2 372, 16 141, 1 317 et 2·10⁻⁶ du § 5 sont bien dans `relecture/`.

## 4. Non vérifié
Les références du § 6 ; les programmes `optimum.py` et `pics_LH.cpp`. Les tests numériques ne sont pas des preuves.
