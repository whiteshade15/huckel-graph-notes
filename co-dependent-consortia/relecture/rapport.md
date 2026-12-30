# Relecture adverse de note.md (30/12/2026)

**Verdict : aucune erreur grave. Les théorèmes 1, 2, 3 et les lemmes tiennent.** Un manque de portée est important (M1), et deux compléments prouvés renforcent la note (C1, C2).

## M1. À ajouter : la réponse dépend de la définition (ż = 0 ou ż ≥ 0)
L'article dit que sa borne vaut aussi avec « ẏ ≥ 0 et ż ≥ 0 » ou avec les équilibres. Avec apport, les trois versions se séparent.
- ż = 0 (définition de l'article) et équilibres : A et B sont des contre-exemples (z3, n = 2, 3 pour les équilibres).
- **ẏ ≥ 0 et ż ≥ 0 : m ≥ n reste vrai avec apport, pour toutes les constantes.** A et B n'y sont pas co-dépendants (z3 trouve un état mixte).
  Preuve. n ≥ 2, m = n−1. L'étape 1 de l'article marche encore : Σ v_s = 0 est la seule relation, donc les v_s engendrent R^m. Écrivons (1,…,1) = Σ c_s v_s = Σ w_s v_s avec w_s = c_s − min c. Alors w ≥ 0, w a un zéro et w ≠ 0. À z inchangé, (w_s y_s) donne ẏ ≥ 0 et ż = Δ(z⁰−z) + (1,…,1), où Δ(z⁰−z) est le ż de l'état complet, donc ≥ 0. Cet état est mixte : contradiction. ∎
Le « Non » du théorème 1 doit donc préciser « au sens de l'article (ż = 0) ».

## C1. Renforcement du théorème 3 : (v) au moins un phénotype se reproduit avec moins d'une molécule de médiateur
Si |A_i| = Σ_p A_{i,p} ≥ 1 pour tout phénotype i, alors m ≥ n, même avec apport et réglage exact.
Preuve. Pour t > 1 et y ≥ 0 : M_s(tz)y − t M_s(z)y a pour coordonnées k_i z^{A_i}(t^{|A_i|} − t) y_i + (t−1) δ_i y_i ≥ 0. Donc λ_s(tz⁰) ≥ 0 pour tout s. Comme z⁰ ≠ 0 par (i), cela contredit le lemme clé. ∎
Avec des coefficients entiers, un contre-exemple exige donc un phénotype qui se reproduit sans aucun médiateur (la souche n de A et B). C'est la limite biologique la plus parlante.
Le seuil 1 est exact : **exemple D**, n = 2, m = 1, apport 1, disparitions 1 ; s + p → 2s (1) ; t + ½p → 2t (3), t + p → ∅ (2), t → t + p (5). Co-dépendant (z3).

## C2. La question laissée ouverte en section 8 est résolue : oui
**Exemple C**, n = 3, m = 2, apports 1, disparitions 1 sauf a (2). p est signal seulement (ni nourriture ni poison), q est nourriture et signal.
- Souche 1 : a → 2a (1), b → 2b (3/2), a + p → b (1), b + q → a (1), b → b + q (2).
- Souche 2 : e + q → 2e (1).
- Souche 3 : c → 2c (2), d → 2d (1/2), c + p → d (1), c → c + p (2).
État complet : z = (1,1), a = 1, b = 2, e = 2, c = 1, d = 2.
Aucune mixte : λ_1 ≥ 0 ⇔ z_q ≤ (1+z_p)/2 ; λ_2 ≥ 0 ⇔ z_q ≥ 1 ; λ_3 ≥ 0 ⇔ z_p ≤ 1. La souche 1 consomme p et fabrique q, la 2 consomme q, la 3 fabrique p : chaque paire se contredit. z3 : 6 sous-ensembles sur 6 exclus.

## Erreurs mineures
1. Section 1 et théorème 2 : il manque « n ≥ 2 ». Pour n = 1, m = 0, la co-dépendance est robuste, et le théorème 2 de l'article suppose n ≥ 2.
2. Théorème 2, « Hors de cet ensemble, m ≥ n » : mal formé, car m est fixé. Écrire : « hors de cet ensemble, le réseau n'est pas co-dépendant ». Plus fort, sans effort : la preuve donne n égalités indépendantes λ_s(z⁰) = 0, une par souche, chacune ne portant que sur les constantes de sa souche et sur z⁰.
3. « La condition est retirée du code » : elle est déplacée. `MINPS` ne l'impose plus, mais elle reste un champ (`noDualRole`) de la couche booléenne `BINRB`, et `RBSupport.lean` l'explique. L'article écrit A_i ∈ R^M et « Any phenotype may produce or consume any mediator » : à citer.
4. Théorème 3, dernière phrase : ambiguë. Écrire « nourriture et (poison ou signal) ». Préciser que « nourriture » exclut une consommation par la seule production.
5. Section 8 : si le lemme clé tombait, (i) resterait ; seuls (ii)-(iv) tomberaient.
6. Section 7 : « vraie pour tout système non réglé » → « pour presque tout choix des constantes ». Le fait « ± 0,01 » vaut pour tout n : si k < n, Σ z_j ≥ n−1 > k−1 force y_n = 0, puis tout est absent ; si k = n+ε avec 0 < ε < 1, la souche n seule avec y_n = ε/(1−ε) est non déclinante.
7. Notation : Δ désigne à la fois diag(δ_p) et le simplexe.

## Vérifié, et comment
- **Modèle.** Types de réactions, phénotypes, signaux, co-dépendance comparés à l'article et à `MINPS.lean`. A_i = 0 est permis (exemple 5 des auteurs). Un signal qui est aussi nourriture n'est interdit nulle part. Citations exactes, commit exact.
- **Théorème 1.** Preuve relue ligne à ligne. `r1_exemples.py` : état complet exact n = 2 à 40 ; tous les états mixtes exclus pour n = 2 à 5.
- **Lemme clé.** Relu : P convexe donc degré constant ; semi-continuité par graphe fermé et compacité ; seule la continuité en z sert, donc A réels et z⁰ au bord conviennent ; m = 1 correct.
- **Lemme K.** Preuve relue (la trace isole λ, seule valeur propre de partie réelle maximale, même si K est réductible). 40 000 tirages, dont 28 796 réductibles : hausse ≤ 2e-14.
- **Théorème 2.** Point fixe relu, faces z_p = 0 comprises. 7 103 réseaux non réglés avec état complet : tous ont un état mixte.
- **Théorème 3 et (v).** 80 077 essais (m = 1 et 2, 1 ou 2 phénotypes) : un état mixte existe à chaque fois le long du chemin de la preuve, près de z⁰ (`r3.txt`).
  Attention : dans `r2.txt`, 91 réseaux interdits sont marqués « CO-DEPENDANT ». Ce sont des artefacts de grille (état mixte à moins de 0,003 de z⁰, ou sur une droite exacte). Tous sont éliminés dans `r4.txt`. Les quelques lignes « libre VIOLE » n'ont pas été reprises une à une.

## Point le plus fragile
Mathématiquement, le lemme clé reste le maillon qui porte le plus, mais je n'y vois pas de trou. En pratique, c'est la portée : le résultat négatif exige ż = 0 exactement (M1), un réglage exact (théorème 2) et une souche qui vit presque sans médiateur (C1).
Non vérifié : l'antériorité (section 8), l'attribution à Karlin. Les tests numériques sont flottants et ne prouvent rien.
