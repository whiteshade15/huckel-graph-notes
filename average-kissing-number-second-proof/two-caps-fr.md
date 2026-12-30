# Deux caps sur un même mur : preuve complète

Cyrus White (whiteshade15), 25 décembre 2026. Non relu par un spécialiste. Texte, preuve et programme produits avec Claude, une IA d'Anthropic. Complète la proposition 1 de [note.md](note.md), dont on garde les notations.

## Énoncé

Σ est un ensemble fini convexe de chambres contenant 1. On prend deux caps différents : b(v) sur la chambre 1, et g b(w) sur la chambre g ∈ Σ, avec v, w ∈ T. On suppose qu'ils sont portés par le même mur.

**Proposition.** ⟨b(v), g b(w)⟩ ≤ −3/2 − √5 = −3,736… < −1. Les deux boules sont donc disjointes, et ne se touchent même pas.

La marge est large : il suffisait d'obtenir −1.

## 1. Formules exactes

Rappel : τ² = τ + 1, α² = 5 + 2√5, b(v) = (2τv, α), m_v = (αv/τ, τ), κ = α(2 − τ), z(v) = b(v) − κm_v.

- **z(v) = (v, κ).** En effet 2τ − α²(2 − τ)/τ = 1 et α − κτ = α(1 − 2τ + τ²) = α(2 − τ) = κ.
- **⟨z(v), z(w)⟩ = v·w − κ² ≤ 1 − κ².** (1)
- **⟨z(v), m_w⟩ = −(α/τ)(1 − v·w)**, car κτ = α/τ. C'est 0 si w = v. Pour w ≠ v dans T, on a v·w ≤ 1/2, donc c'est ≤ −η, où η = α/(2τ), avec égalité si v·w = 1/2. (2)
- η² = (5 + √5)/8, et 2τ²η² = 5/2 + √5. (3)

## 2. Réduction

Le mur commun est celui de m_v et de g m_w, donc g m_w = ±m_v. Comme Σ est convexe et contient 1, la chambre C est du côté ⟨x, g m_w⟩ ≤ 0. Elle est aussi du côté ⟨x, m_v⟩ ≤ 0. Donc

g m_w = m_v. (4)

Si g = 1, alors w = v et les deux caps sont les mêmes. Donc g ≠ 1. Avec b = z + κm, ⟨z(v), m_v⟩ = 0 et ⟨g z(w), m_v⟩ = ⟨z(w), m_w⟩ = 0, on obtient

⟨b(v), g b(w)⟩ = ⟨z(v), g z(w)⟩ + κ². (5)

## 3. Lemme : les quatre premières lettres de g

**Lemme.** Si g ≠ 1 vérifie (4), il existe u ∈ T avec u·w = 1/2 et une écriture réduite g = g₁p, où p = s_w s_u s_w s_u. (On applique d'abord s_u.)

*Preuve.* Soit s_u la première réflexion appliquée dans un mot réduit de g, c'est-à-dire ℓ(g s_u) < ℓ(g). Alors g m_u est une racine négative. Comme g m_w = m_v est positive, u ≠ w. Soit D = ⟨s_u, s_w⟩. On écrit g = g₁p avec p ∈ D et g₁ de longueur minimale dans g₁D. Alors ℓ(g) = ℓ(g₁) + ℓ(p), et g₁m_u, g₁m_w sont des racines positives. On a p ≠ 1, sinon g m_u = g₁m_u serait positive.

*p m_w est m_u ou m_w.* On écrit p m_w = a m_u + b m_w. Les coefficients a et b sont de même signe, et ils sont ≥ 0 car g₁(p m_w) = m_v est positive. Supposons a, b > 0. D'après (2), ⟨z(v), x⟩ ≤ 0 pour toute racine positive x. Or

0 = ⟨z(v), m_v⟩ = a⟨z(v), g₁m_u⟩ + b⟨z(v), g₁m_w⟩,

donc les deux termes sont nuls. Une racine positive est une combinaison Σ c_x m_x avec c_x ≥ 0, et ⟨z(v), m_x⟩ < 0 pour x ≠ v. Donc g₁m_u et g₁m_w sont toutes deux multiples de m_v. C'est impossible, car m_u et m_w sont indépendants. Donc a = 0 ou b = 0. Comme toutes les racines ont pour norme 1, p m_w est m_w ou m_u.

*Le cas p m_w = m_w est impossible.* p commuterait avec s_w. Dans un groupe diédral d'ordre 10 ou infini, le centralisateur d'une réflexion s_w est {1, s_w}. Or p ≠ 1, et s_w change m_w en −m_w.

*Le cas p m_w = m_u.* Alors p s_w p⁻¹ = s_u. Dans le groupe diédral infini, s_u et s_w ne sont pas conjuguées. Donc D est d'ordre 10, c'est-à-dire u·w = 1/2. Soit w₀ = s_u s_w s_u s_w s_u = s_w s_u s_w s_u s_w l'élément le plus long. Il échange m_w et −m_u. Donc w₀s_w = s_w s_u s_w s_u envoie m_w sur m_u. Deux éléments de D qui envoient m_w sur m_u diffèrent par un élément fixant m_w, donc sont égaux. Ainsi p = s_w s_u s_w s_u. ∎

## 4. Conclusion

**Effet de p.** On part de z(w), avec ⟨z(w), m_w⟩ = 0 et ⟨z(w), m_u⟩ = −η par (2), et ⟨m_u, m_w⟩ = −cos(π/5) = −τ/2. Les quatre réflexions u, w, u, w ajoutent successivement 2η m_u, 2τη m_w, 2τη m_u, 2η m_w. Comme 2 + 2τ = 2τ²,

p z(w) = z(w) + 2τ²η (m_u + m_w). (6)

**Effet de g₁.** Par le fait (F) de la note, les lettres suivantes n'ajoutent que des termes c_j m_{f_j} avec c_j ≥ 0. Comme ⟨z(v), m_x⟩ ≤ 0 pour tout x ∈ T, on a

⟨z(v), g z(w)⟩ ≤ ⟨z(v), z(w)⟩ + 2τ²η (⟨z(v), m_u⟩ + ⟨z(v), m_w⟩).

Comme u ≠ w, l'un des deux au moins est différent de v. La parenthèse est donc ≤ −η par (2). Avec (1), (3) et (5) :

⟨b(v), g b(w)⟩ ≤ (1 − κ²) − (5/2 + √5) + κ² = **−3/2 − √5**. ∎

## 5. Remarque : quand les murs coïncident

La note utilise ce cas quand ⟨m_v, g m_w⟩ ≥ 1. Les demi-espaces extérieurs sont alors emboîtés. Si celui de m_v est contenu dans celui de g m_w, la chambre s_v est hors des deux murs, alors que 1 est du bon côté des deux. Les deux murs séparent donc 1 et s_v. Ces chambres sont voisines, un seul mur les sépare, donc les murs coïncident. L'autre emboîtement se traite de même avec g et g s_w.

## 6. Contrôles (two-caps-check.py)

- Les identités de la section 1 et (3) sont vérifiées en calcul exact sur Q(√5). Pour (6), le calcul exact contrôle seulement que le vecteur obtenu est bien sur le mur de m_u ; les quatre coefficients ont été refaits à la main.
- Tous les mots de longueur 1 à 4 dans les 24 réflexions ont été parcourus, en virgule flottante. Les seuls g ≠ 1 qui vérifient (4) sont les 192 éléments s_w s_u s_w s_u avec u·w = 1/2, comme le dit le lemme. Leur produit vaut −2 − √5 = −4,236…
- Sur 20 000 enchaînements au hasard de 1 à 3 pas de ce type, le plus grand produit est aussi −4,236…, sous la borne prouvée.

## 7. Ce qui change par rapport à la note

- L'argument de la note était correct mais très condensé. Je n'y ai pas trouvé d'erreur. La valeur est la même : −3,7360… = −3/2 − √5.
- Ici on travaille directement avec g. Le passage par d et le choix des signes ne sont plus nécessaires.
- Ce cas ne dépend plus d'aucun programme : toutes les valeurs s'obtiennent à la main.

## 8. Faits standard utilisés, cités sans preuve

1. Γ est un groupe de Coxeter dont les générateurs sont les 24 réflexions s_v (Vinberg).
2. Toute racine est positive ou négative, et ℓ(g s_u) < ℓ(g) équivaut à g m_u négative.
3. Dans une classe g₁D, l'élément minimal g₁ vérifie ℓ(g₁p) = ℓ(g₁) + ℓ(p) et envoie m_u et m_w sur des racines positives.
