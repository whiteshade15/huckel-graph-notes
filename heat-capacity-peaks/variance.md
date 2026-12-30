# Une molécule à n sites montre au plus n paliers de titrage

Cyrus White (whiteshade15), 30 décembre 2026.

> **Réserves.** Textes, preuves, programmes et relectures ont été produits avec une IA (Claude) ; aucun spécialiste humain ne les a relus. Aucune affirmation de nouveauté. Pour le titrage, l'énoncé découle d'un théorème connu : voir `../titration-buffer-maxima/note.md`. Les sources du § 8, dont Di Cera et Chen 1993, n'ont pas pu être lues en entier.

Statuts : [P] prouvé ici, [C] cité et lu, [S] source lue en résumé seulement, [G] conjecturé.

**Mise à jour du 30/12 au soir.** Pour le titrage (λ_i = i), les théorèmes A et B sont remplacés par un résultat plus général à preuve plus courte : `../titration-buffer-maxima/note.md` (mélanges coopératifs, avec l'eau). C'est un corollaire court d'un théorème connu (Carnicer, Goodman, Peña 1995). Ce qui reste propre à cette note : le théorème A pour des exposants λ_i réels QUELCONQUES (variance de l'énergie), que ce corollaire ne donne pas : il donnerait seulement |Λ + Λ| − 2 changements, plus que 2n − 1 en général.

## 1. Énoncé

Une molécule fixe de 0 à n ligands (ou protons). Son polynôme de liaison est P(x) = a_0 + a_1 x + … + a_n x^n, avec tous les a_i > 0 et x l'activité du ligand libre. Aucune autre hypothèse : la coopérativité est permise, donc les racines de P peuvent être complexes. Avec t = ln x, le nombre moyen de ligands fixés est m(t) = d ln P/dt et le pouvoir tampon intrinsèque, sans l'eau, est proportionnel à β(t) = m'(t), la variance du nombre de ligands fixés.

**Théorème A [P].** Soient λ_0 < … < λ_n des réels (n ≥ 1), a_i > 0, P(t) = Σ a_i e^{λ_i t} et β = (ln P)''. Alors β' change de signe au plus 2n − 1 fois sur R. Donc β a au plus n maxima locaux, et m au plus 2n − 1 points d'inflexion (changements de concavité). Pour λ_i = i, tout nombre de maxima de 1 à n est atteint.

Lectures :
- titrage : la courbe d'un acide à n protons, eau et dilution négligées, a au plus 2n − 1 inflexions, dont au plus n zones tampons ;
- si l'on observe k maxima du pouvoir tampon intrinsèque d'UNE espèce, elle a au moins k sites, coopératifs ou non ;
- physique statistique : pour n + 1 niveaux d'énergie distincts, dégénérescences quelconques, la variance de l'énergie en fonction de 1/T (signe quelconque) a au plus n maxima. Cela ne dit rien directement de la capacité calorifique, qui porte un facteur 1/T² (voir §5).

**Théorème B [P].** Pour un mélange d'acides dont les sites sont indépendants (tous les polynômes de liaison ont leurs racines réelles), à concentrations c_j > 0 quelconques, avec N sites au total : le pouvoir tampon sans l'eau a au plus N maxima locaux ; avec les termes de l'eau A e^t + B e^{−t} (A, B > 0), il en a encore au plus N, et au plus 2N + 1 inflexions.

## 2. Ce qui était connu
- n = 2, sans l'eau : un ou deux maxima, seuil K1/K2 = 16. H. C. Jung, Zenodo 25141035 (13/12/2026) [S], qui présente ce seuil comme classique.
- n = 2, avec l'eau, cas centré : diagramme exact, H. C. Jung, Zenodo 25640402 (26/12/2026) [S]. Le cas n = 3 y est posé en question ouverte.
- Titrages [S] : Meites et Goldman 1963 (S0003267000886481), position des inflexions, acides monobasiques ; Stokes 1963, nombre et position des inflexions pour 1 et 2 protons ; Hamann 1970, conditions d'existence des inflexions des polyacides. Références complètes au §8.
- Fixation [S] : Di Cera et Chen 1993, capacité de fixation vue comme densité de probabilité ; Bardsley 1980, hessiens des polynômes de liaison. Non lus en entier.
- Capacité calorifique [S] : arXiv 1504.07525 signale en passant que trois pics demandent quatre niveaux.
- Le fait que le nombre de changements de signe décroît pour une équation parabolique linéaire remonte à Sturm, et remonter le flot de la chaleur pour compter des modes est une technique connue (Carreira-Perpiñán et Williams 2003, mélanges de gaussiennes [S]) ; le lemme 1 en donne une preuve complète pour notre cas.
- Recherches faites : web, OpenAlex, Zenodo (partielle, serveur saturé), issues GitHub. Aucun énoncé pour n quelconque trouvé ; cela ne prouve pas la nouveauté.

## 3. Preuve du théorème A

**Le flot.** Pour s réel, soit P(t,s) = Σ a_i e^{λ_i t + λ_i² s}. Alors P_s = P_tt. Avec u = ln P : u_s = u'' + u'². En dérivant, m = u' vérifie m_s = m'' + 2mm' ; β = u'' vérifie β_s = β'' + 2mβ' + 2β² ; et w = β' = κ_3 vérifie

  w_s = w'' + 2m w' + 6β w.  (1)

C'est une équation linéaire en w, à coefficients continus et bornés (λ_0 ≤ m ≤ λ_n, 0 < β ≤ (λ_n − λ_0)²). À s = 0 on retrouve la fonction de départ.

**Notations.** p_i(t) ∝ a_i e^{λ_i t + λ_i² s} sont les poids normalisés, g le plus petit écart entre λ successifs, D = λ_n − λ_0, q_0 = g⁴/(50 D⁴).

**Lemme 0 (un état domine).** Si q = 1 − p_i ≤ q_0, alors : (a) κ_4 > 0 ; (b) si i = n, κ_3 < 0 ; si i = 0, κ_3 > 0.
Preuve. Soient d_j = λ_j − λ_i, donc g ≤ |d_j| ≤ D pour j ≠ i, et δ = m − λ_i, donc |δ| ≤ Dq. On a κ_3 = Σ_{j≠i} p_j (d_j − δ)³ − p_i δ³, d'où |κ_3 − Σ p_j d_j³| ≤ 12D³q² + D³q³ ≤ 13D³q². Si tous les d_j sont négatifs, κ_3 ≤ −g³q + 13D³q² < 0, car q ≤ q_0 < g³/(13D³). Le cas i = 0 est symétrique. Ensuite κ_4 = μ_4 − 3κ_2², avec μ_4 ≥ Σ_{j≠i} p_j (d_j − δ)⁴ ≥ q (g/2)⁴, car Dq ≤ g/2, et κ_2 ≤ Σ p_j d_j² ≤ D²q. Donc κ_4 ≥ q (g⁴/16 − 3D⁴q) > 0, car q ≤ q_0 < g⁴/(48D⁴). ∎

**Lemme 1 (Sturm).** Pour s_0 < s_1, le nombre de changements de signe de w(·,s_1) est au plus celui de w(·,s_0).
Preuve. Quand t → +∞, p_n → 1 uniformément pour s dans [s_0,s_1], et de même p_0 → 1 quand t → −∞. Par le lemme 0 il existe T, qu'on prend aussi plus grand que tous les |t_i| choisis ci-dessous, tel que w > 0 pour t ≤ −T et w < 0 pour t ≥ T, pour tout s de [s_0,s_1]. On travaille dans le rectangle R = [−T,T] × [s_0,s_1].
Soient t_1 < … < t_k des points où w(·,s_1) a des signes alternés. Soit Ω_i la composante connexe, dans R, de l'ensemble où w a le signe de w(t_i,s_1), contenant (t_i,s_1). *Ω_i touche s = s_0.* Si Ω_i rencontre un côté t = ±T, elle contient tout ce côté, car w n'y change pas de signe, donc un point de s = s_0. Sinon, supposons qu'elle ne touche ni les côtés ni s = s_0. Soient K > sup 6β et v = e^{−Ks}|w| ; v s'annule sur le bord de Ω_i relatif à R, donc v atteint son maximum positif sur l'adhérence de Ω_i en un point de Ω_i avec |t| < T et s > s_0. En ce point v' = 0, v'' ≤ 0, v_s ≥ 0, alors que (1) donne v_s = v'' + 2m v' + (6β − K) v < 0 : contradiction.
On relie donc (t_i,s_1) à un point (x_i,s_0) par un arc simple dans Ω_i. Les arcs de i et i + 1 sont disjoints, car les signes sont opposés. Si x_{i+1} < x_i, leurs extrémités seraient entrelacées sur le bord du rectangle, et deux arcs d'un disque fermé à extrémités entrelacées se coupent : contradiction. Donc x_1 < … < x_k, avec des signes alternés à s = s_0. ∎

**Lemme 2 (état initial).** Pour s = −σ avec σ assez grand, w change de signe exactement 2n − 1 fois.
Preuve. Soit g_i = λ_i − λ_{i−1}. On a p_i/p_{i−1} = exp(g_i (t − t_i)), avec t_i = σ(λ_{i−1} + λ_i) + ln(a_{i−1}/a_i)/g_i. Comme les λ croissent strictement, t_{i+1} − t_i → +∞ avec σ. Soit R fixé avec n e^{−gR} < q_0.
- Pour t_i + R ≤ t ≤ t_{i+1} − R (1 ≤ i ≤ n − 1), chaque p_j/p_i est ≤ e^{−gR}, donc 1 − p_i ≤ q_0 : κ_3 est strictement croissante (κ_4 > 0) et y change de signe au plus une fois. Pour t ≤ t_1 − R et t ≥ t_n + R, κ_3 a un signe constant (lemme 0).
- Pour |t − t_i| ≤ R, les poids autres que p_{i−1} et p_i tendent uniformément vers 0. Donc κ_3/κ_2 converge, avec sa dérivée, uniformément vers la valeur à deux états, −g_i tanh(g_i(t − t_i)/2), dont la dérivée est majorée par une constante négative sur la fenêtre. Pour σ grand, κ_3 y change donc de signe exactement une fois, de + à −.
Aux bords des fenêtres les signes sont − en t_i + R et + en t_{i+1} − R, donc il y a exactement un changement dans chaque intervalle intermédiaire. Total : n + (n − 1). ∎

**Fin.** Lemme 2 en s = −σ puis lemme 1 de −σ à 0 : β' change de signe au plus 2n − 1 fois. Elle est positive en −∞ et négative en +∞, et analytique non nulle ; les maxima locaux de β sont ses changements de + à −, au plus n.

**Valeurs atteintes (λ_i = i).** Soit 1 ≤ k ≤ n. Les k + 1 exposants {0, …, k − 1, n} avec s = −σ grand donnent exactement k maxima, aux zéros simples de κ_3 (lemme 2 ; les zéros sont simples car (κ_3/κ_2)' ≠ 0 ou κ_4 ≠ 0). On ajoute les exposants manquants avec un poids ε. Ici q_0 = 1/(50n⁴) est celui de la liste complète {0, …, n}. Hors d'un compact fixe, l'état 0 ou l'état n domine avec q ≤ q_0, uniformément pour ε petit, puisque les exposants ajoutés sont strictement entre 0 et n : pas de zéro (lemme 0). Dans le compact, les zéros simples persistent sans s'ajouter. ∎

## 4. Preuve du théorème B

Un site indépendant de constante ln K = −θ contribue par K(t − θ), avec K(t) = e^t/(1 + e^t)². Le pouvoir tampon sans l'eau est donc b(t) = Σ_{j=1}^N c_j K(t − θ_j), c_j > 0 ; on regroupe les θ_j égaux.
**Fait.** Σ_{j=1}^r m_j K(t − η_j), avec η_1 < … < η_r et m_j réels non tous nuls, change de signe au plus autant de fois que la suite m_1, …, m_r. En effet, avec x = e^t et y_j = e^{η_j}, K(t − η_j) = x y_j/(x + y_j)², et 1/(x + y)² = ∫_0^∞ v e^{−vx} e^{−vy} dv. La somme vaut donc x ∫_0^∞ v e^{−vx} G(v) dv, où G(v) = Σ m_j y_j e^{−v y_j}. Par la règle de Descartes pour les sommes d'exponentielles, G change de signe au plus autant de fois que (m_j). Une transformée de Laplace ne crée pas de changement de signe : si v G(v) en a r, on multiplie la transformée par e^{x v_1}, v_1 premier changement, on dérive, et on conclut par récurrence avec Rolle. ∎

b'(t) est la limite, quand h → 0+, de Σ c_j [K(t − θ_j + h) − K(t − θ_j)]/h. Pour h petit ce sont 2N masses, ordonnées, de signes +, −, +, −, … : au plus 2N − 1 changements de signe. Ce nombre n'augmente pas à la limite, car une suite finie de signes stricts alternés de b' persiste pour h petit. Comme b' > 0 en −∞ et b' < 0 en +∞, b a au plus N maxima.

Avec l'eau : A e^{M} K(t − M) → A e^t et B e^{M} K(t + M) → B e^{−t} quand M → +∞, avec les dérivées, uniformément sur tout compact. Soit b_M la somme à N + 2 noyaux ainsi obtenue : b_M' a au plus 2N + 3 changements de signe, commence par + et finit par −. La limite b' est négative en −∞ et positive en +∞. Si b' avait k signes alternés, avec premier signe − et dernier +, b_M' aurait les mêmes pour M grand, plus un + avant et un − après : k + 2 signes, donc k + 1 ≤ 2N + 3 changements, et b' en a k − 1 ≤ 2N + 1. Les signes alternent de − à +, donc au plus N passages de + à −. ∎

## 5. Conjectures [G]
Aucun contre-exemple trouvé par montée locale répétée (`recherche_extensions.cpp`, calcul flottant, 6 à 20 s par cas ; ce ne sont pas des preuves).
1. **PROUVÉ depuis (`../titration-buffer-maxima/`).** Avec l'eau, coopérativité permise : β + A e^t + B e^{−t} a au plus n maxima. Testé : n = 1, 2, 3, 4, 6.
2. **PROUVÉ depuis (`../titration-buffer-maxima/`).** Mélange de molécules coopératives, concentrations quelconques : au plus Σ n_j maxima. Testé : deux espèces, (1,1), (1,2), (2,2), (1,3), (2,3), (3,3).
3. **Capacité calorifique** (prouvée pour trois niveaux, et à hauteur égale pour n quelconque : voir `note.md`) : un système à n + 1 niveaux distincts a au plus n maxima de C(T) pour T > 0. Testé : n = 1 à 5, énergies et dégénérescences réelles.
4. **Énoncé plus fort** (prouvé pour n = 2, `note.md`) : la dérivée schwarzienne de m = P'/P, c'est-à-dire κ_4/κ_2 − (3/2)(κ_3/κ_2)², s'annule au plus 2n − 2 fois. Posé pour des λ réels quelconques. Testé : n = 2, 3, 4, 6 (λ_i = i), puis n = 2 à 8 avec λ réels en relecture. Il entraîne 3 : si r = β^{−1/2}, un extremum de t²β est un zéro de t r' − r, dont la dérivée est t r'', et r''/r = −(1/2)·(schwarzienne) ; Rolle, sur t > 0, donne au plus 2n − 1 zéros distincts ; comme C > 0 tend vers 0 aux deux bouts, C a au plus n maxima. Il entraîne aussi A. Pour n = 1 la schwarzienne vaut −g²/2 : 3 et 4 y sont vraies.
Impasse notée : le même flot appliqué à 3 ou à 4 laisse un terme source qui peut créer des changements de signe ; appliqué à 1 et 2, il ne donne pas d'équation fermée.

## 6. Vérifications
- `python3 exact.py` (sympy, environ 1 min, graine 1, sortie attendue `exact.txt`) : identités du flot ; seuil 16 ; comptage exact des changements de signe de κ_3 pour 300 polynômes à coefficients entiers pour chaque n de 1 à 7 : jamais plus de 2n − 1.
- `g++ -O3 -march=native recherche_molecule.cpp -o h && ./h n graine secondes` : recherche flottante d'un contre-exemple au théorème A, n = 3 à 8, 10, 14 : aucun.

- `relecture/` : programmes écrits séparément par le relecteur. Théorème A : environ 26 millions d'évaluations flottantes, n = 2 à 8, exposants réels compris ; 1 957 polynômes entiers comptés exactement, jamais plus de 2n − 1 (κ_3) ni 2n − 2 (schwarzienne), bornes atteintes pour chaque n de 2 à 8. Conjectures : environ 12, 30, 28 et 42 millions d'évaluations selon le relecteur (19,7 millions archivées pour la troisième), aucune violation. Flot : 2 438 départs, le nombre de changements de signe n'augmente jamais.

## 7. Fragilités
- Le plus fragile est la nouveauté : Di Cera et Chen (1993), Bardsley (1980) et les articles de titrage de 1963-1970 ne sont pas lus en entier.
- Le théorème A repose sur le lemme 1 (planarité et principe du maximum) ; s'il était faux, A tomberait, pas B.
- Relecture adverse séparée faite le 30/12/2026 (même famille d'IA, pas un humain) : aucune erreur grave, compléments intégrés.
- Le théorème A ne couvre ni les mélanges, ni l'eau, ni la dilution, ni les activités non idéales.

## 8. Sources non lues en entier
Question à poser à chacune : y a-t-il une borne, prouvée ou affirmée, sur le nombre de maxima ou d'inflexions en fonction du nombre n de sites ou de protons, pour n ≥ 3 ?
1. E. Di Cera, Z.-Q. Chen, « The binding capacity is a probability density function », Biophysical Journal 65 (1), 164-170, 1993, doi 10.1016/S0006-3495(93)81033-6. La plus importante. Aucun texte obtenu (aussi sur PubMed Central, PMC1225711).
2. R. H. Stokes, « Equivalence Points and Inflexion Points in Acid-Base Titration Curves », Australian Journal of Chemistry 16 (5), 759-773, 1963, doi 10.1071/CH9630759. Résumé lu. Vérifier si la méthode est étendue à plus de 2 protons.
3. S. D. Hamann, « The theory of titration of polybasic acids. II. Conditions for the existence of inflexions near equivalence points », Australian Journal of Chemistry 23 (9), 1749-1765, 1970, doi 10.1071/CH9701749. Résumé lu. Vérifier s'il borne le nombre total d'inflexions ; voir aussi la partie I.
4. L. Meites, J. A. Goldman, « Theory of titration curves », Analytica Chimica Acta 29, 472-479, 1963, doi 10.1016/S0003-2670(00)88648-1, et la suite « Part I. The locations of inflection points on acid-base and related titration curves », même revue, 31, 297, 1964, doi 10.1016/S0003-2670(00)88826-1. Résumés vus : acides à un proton.
5. W. E. Briggs, « Zeros and factors of polynomials with positive coefficients and protein-ligand binding », Rocky Mountain Journal of Mathematics 15 (1), 75-90, 1985, doi 10.1216/RMJ-1985-15-1-75. Accès libre, mais non obtenu. Vérifier s'il traite les extremums de la capacité de fixation.
6. W. G. Bardsley, Journal of Theoretical Biology 85, 45, 1980 (hessiens des polynômes de liaison ; titre exact et auteurs à confirmer, notice non lue). Vérifier le lien entre hessien et inflexions.
