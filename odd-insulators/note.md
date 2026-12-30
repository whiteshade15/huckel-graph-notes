# Odd ipso omni-insulators and conduction-isomorphic graphs

Cyrus White (whiteshade15), 30 December 2026. Not peer reviewed. The computer searches, the proofs and the text were produced with an AI system (Claude) and checked by separate AI reviewers and exact programs. No human has checked the proofs yet.

This note answers Questions 1 and 2, and part of Question 3, of

> A. Birkinshaw, P. W. Fowler, J. Goedgebeur, J. Jooken, *On graphs isomorphic with their conduction graph*, MATCH Commun. Math. Comput. Chem. 93 (2025) 379–413, doi:10.46793/match.93-2.379B, arXiv:2409.13518.

## Results

Let A be the adjacency matrix of a graph G. By that paper, a simple connected graph is an ipso omni-insulator exactly when A is invertible and A⁻¹ has zero diagonal. When A is invertible, the conduction graph has an edge uv (a loop if u = v) wherever (A⁻¹)ᵤᵥ ≠ 0. We write a loop as a diagonal entry 1. G is conduction-isomorphic if it is isomorphic with its conduction graph. A chemical graph is connected with maximum degree at most 3.

1. **Question 1: yes.** There is a chemical ipso omni-insulator of every odd order n ≥ 47.
2. **Question 2: yes.** There is a conduction-isomorphic graph of order 81, and one of order 81m² for every odd m.
3. **Question 3, partial.** No simple connected d-regular conduction-isomorphic graph exists for d = 4 or d = 5.

We do not claim that 47 or 81 is smallest. The case d ≥ 6 of Question 3 is open as far as we know.

`verify.py` checks all examples in exact arithmetic in a few seconds, with no dependency.

## 1. Chemical ipso omni-insulators of odd order

**Lemma 1.** Let W be a real symmetric matrix with zero diagonal, u ≠ v two indices, and p, q nonzero reals. Let W′ be obtained by setting the entries uv and vu to 0 and adding two vertices a, b with W′ᵤₐ = p, W′ₐᵦ = 1, W′ᵦᵥ = q. Let W̃ be W with the entries uv and vu replaced by −pq. Then det W′ = −det W̃, and if W̃ is invertible, W′⁻¹ has zero diagonal if and only if W̃⁻¹ has.

*Proof.* The block of W′ on {a, b} is K = [[0,1],[1,0]] = K⁻¹, with det K = −1. If C is the block from the old vertices to {a, b}, then C K Cᵀ has only the entries uv and vu, both equal to pq, so the Schur complement of K is W̃. With X = W̃⁻¹, the block of W′⁻¹ on the old vertices is X, and the block on {a, b} is K + K Cᵀ X C K, whose diagonal is (q²Xᵥᵥ, p²Xᵤᵤ). ∎

**Lemma 2.** Replacing an edge of an ipso omni-insulator by a path of five edges gives an ipso omni-insulator with four more vertices.

*Proof.* Let the path be u, a, b, c, e, v. By Lemma 1 for the pair (c, e) with p = q = 1, it is equivalent to the path u, a, b, v with weights 1, 1, −1. By Lemma 1 for (a, b) with p = 1, q = −1, this is equivalent to an edge uv of weight 1, which is the original graph. ∎

The operation keeps the graph simple and connected, and keeps the maximum degree at most 3. `verify.py` contains an example of order 47 (60 edges) and one of order 49 (61 edges). As 47 ≡ 3 and 49 ≡ 1 modulo 4, Lemma 2 gives every odd order n ≥ 47. ∎

The examples were found by simulated annealing on small matrices with entries 0, ±1 whose inverse has zero diagonal, followed by splitting of the vertices of degree above 3 and sign switching to reduce the number of entries −1; Lemma 1 then replaces each edge of weight −1 by a path of three edges.

## 2. Conduction-isomorphic graphs of odd order

For an invertible matrix M let φ(M) be the 0/1 matrix of the support of M⁻¹.

**Lemma 3.** Let A, B be symmetric invertible 0/1 matrices, possibly with nonzero diagonal entries, such that φ(A) = B and φ(B) = A. Then the graph of A ⊗ B is isomorphic with its conduction graph. It has no loop if A has zero diagonal.

*Proof.* (A ⊗ B)⁻¹ = A⁻¹ ⊗ B⁻¹ has support B ⊗ A, and exchanging the two coordinates maps B ⊗ A to A ⊗ B. The diagonal entries of A ⊗ B are the products AᵢᵢBⱼⱼ. ∎

The point is that B may have loops, so A itself need not be an ipso omni-insulator.

**Order 81.** Let A be the simple graph on 9 vertices with 20 edges and graph6 code `HEhbtiz`, and B = φ(A), which has 17 edges and 3 loops. Rows of A and B:

    A = 000110011 000101100 000011111 110000111 101000101 011000010 011110001 101101001 101110110
    B = 110111011 100110100 000111000 111000000 111011101 101010010 010010010 100001100 100010001

An exact computation gives φ(B) = A. So A ⊗ B is a simple conduction-isomorphic graph of order 81, with 740 edges; it is connected. `verify.py` also inverts the 81 × 81 matrix directly.

**Order 81m².** Let T be the m × m matrix with Tᵢⱼ = 1 for i + j ≤ m + 1, and H the one with Hᵢⱼ = 1 for i + j ∈ {m + 1, m + 2} (all other entries 0). Then T⁻¹ has entry 1 for i + j = m + 1 and −1 for i + j = m + 2, and H⁻¹ = (−1)^(m+1) D T D with D = diag((−1)ⁱ). Hence φ(T) = H and φ(H) = T. The inverse of A ⊗ B ⊗ T ⊗ H has support B ⊗ A ⊗ H ⊗ T, which is the same matrix up to a permutation of coordinates, and the diagonal is zero because that of A is.

Connectedness: a connected graph with an odd cycle or a loop has an adjacency matrix with an entrywise positive power, and then all later powers are positive too, so this property passes to tensor products. It holds for A ⊗ B, which is connected and, being invertible of odd order, not bipartite; for T, whose first vertex is adjacent to all vertices and has a loop; and for H, which has a loop and is connected, since otherwise H, and so T = φ(H), would be block diagonal up to a permutation. ∎

## 3. Regular graphs of degree 4 and 5

A conduction-isomorphic d-regular graph (simple and connected) has an invertible adjacency matrix, by Corollary 2 of the paper, and each row and column of its inverse has exactly d nonzero entries. So the next two statements exclude d = 4 (and 2, 3) and d = 5.

Let β(s) be the largest determinant of an s × s matrix with entries 0, 1. By complete enumeration (`verify_d5.py`), β(1), …, β(5) = 1, 1, 2, 3, 5; and β is nondecreasing (add a diagonal block 1).

**Proposition 4.** Let M be an invertible 0/1 matrix with d ones in each row and column. If a column x of M⁻¹ has s nonzero entries, then d ≤ β(s).

*Proof.* Let Mx = eᵥ, let T be the support of x and let rᵤ ∈ {0,1}ᵀ be the restriction of row u to T. The columns of M indexed by T are independent, so the vectors rᵤ span ℚᵀ. Column sums give Σᵤ rᵤ = d·1, where 1 is the all-ones vector; hence d(x·1) = Σᵤ x·rᵤ = 1 and x·1 = 1/d. Let L be the lattice generated by the rᵤ. The form y ↦ x·y is integral on L, so k·1 ∈ L forces d | k. As d·1 ∈ L, the class of 1 in ℤᵀ/L has order exactly d. Pick s independent vectors among the rᵤ, with determinant Δ. The index of L divides Δ, so d divides Δ and d ≤ |Δ| ≤ β(s). ∎

For s = d this fails for d = 2, 3, 4, as β(d) < d. The case d = 3 was already proved in the paper. As β(5) = 5, Proposition 4 does not exclude d = 5.

**Proposition 5.** No invertible 0/1 matrix M with 5 ones in each row and column has an inverse with exactly 5 nonzero entries in each row and column.

*Proof.* Use the notation above with d = s = 5. Every choice of five independent rᵤ has determinant ±5, and one of them must be rᵥ, since the others are orthogonal to x. So 5x is found by solving finitely many 5 × 5 systems. The remaining rᵤ are nonzero vectors orthogonal to x, or zero, and Σᵤ rᵤ = 5·1. The enumeration (`verify_d5.py`, under a second) leaves three possibilities up to the order of T = {1, …, 5}; 124 stands for the row with ones at 1, 2, 4. (The script sorts the coordinates; its output lists B, C, A in this order.)

| type | 5x | rᵥ | other nonzero rᵤ |
|---|---|---|---|
| A | (−1, −1, 3, 2, −2) | 34 | 45; 124 three times; 135 twice; 235 twice |
| B | (2, 2, −3, −1, 1) | 125 | 135; 235; 1234 three times; 45 twice |
| C | (3, −2, −2, 1, 1) | 145 | 245; 345; 1234 twice; 1235 twice |

The hypotheses also hold for Mᵀ, so each row of 5X, for X = M⁻¹, consists of the entries of A, B or C in some order, and zeros. Write Xᵤ for column u of X. Rows with rᵤ = 0 vanish on the columns in T, so differences of these columns of M can be read off the table. If two columns of M satisfy cᵢ − cⱼ = eᵥ − e_w, then multiplying by X gives

  X_w = Xᵥ − eᵢ + eⱼ.  (∗)

*Type C.* Let a, b be the rows with sets 245 and 345. Then c₁ − c₂ = eᵥ − eₐ and c₁ − c₃ = eᵥ − e_b, so by (∗) 5Xₐ and 5X_b are (−2, 3, −2, 1, 1) and (−2, −2, 3, 1, 1) on T. Row 4 of 5X then has the entry 1 in columns v, a, b. No type has three entries 1. So type C does not occur.

*Type B.* Let a, b be the rows with sets 135 and 235. Then c₁ − c₃ = eᵥ − e_b and c₂ − c₃ = eᵥ − eₐ, so 5X_b = (−3, 2, 2, −1, 1) and 5Xₐ = (2, −3, 2, −1, 1). Row 5 of 5X has the entry 1 in columns v, a, b, again impossible. So type B does not occur, for columns or for rows.

*Type A.* Let w be the row with set 45. Then c₃ − c₅ = eᵥ − e_w, so 5X_w = (−1, −1, −2, 2, 3). Row 4 of 5X has the entry 2 in columns v and w. Only type B has two entries 2, and it is excluded. ∎

For d = 6 the same first step leaves many possible columns, and this argument does not settle the case.

## Remarks

- Prior work: we read the published paper, looked at the two works citing it in OpenAlex (30 December 2026; a survey, arXiv:2508.20825, which only lists the topic, and a paper that we could not open and whose title is about carbon emissions) and searched the web and GitHub. We found no earlier answer. We do not claim priority.
- The search quoted in the paper (ipso omni-insulators among chemical graphs up to 16 vertices) and the authors' own search (conduction-isomorphic graphs among connected graphs up to 11 vertices, and chemical graphs up to 22) leave a gap between 17 and 47 for Question 1 and between 13 and 81 for Question 2.
