# Every quantum entropy vector is a coarse-graining of extreme rays of the subadditivity cone

**Problems.** [PC-10969](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10969) (completeness and finite stabilization), [PC-10971](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10971) (Ingleton violation), [PC-10973](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10973) (lifting rays of the SSA cone). All three go back to He, Hubeny and Rota, arXiv:2312.04074.

**Contributor:** JIANG HAN (SKKU SAINT)

## Results

P = {0,1,…,N} is the set of parties with purifier 0. An entropy vector is a function s on subsets of P with s(∅) = 0 and s(T) = s(P∖T). QEC_N is the closed quantum entropy cone, SAC_K the subadditivity cone, Σ_N the cone given by SA and SSA, R_K = ext(SAC_K) ∩ QEC_K, and Δ_N^K the conical hull of all coarse-grainings of R_K to N parties.

**Theorem 1 (splitting gives extreme rays).** Let s ∈ Σ_N have even integer values, with s(T) > 0 for every T other than ∅ and P. Split each party X into s(X) pieces. Let E be the set of all pieces, E_T the pieces of the parties in T, and

S(I) = min over T ⊆ P of [ s(T) + |I △ E_T| ],  I ⊆ E.

Then S spans an extreme ray of SAC_K with K+1 = Σ_X s(X), and S(E_T) = s(T), so s is a coarse-graining of S.

**Theorem 2 (realizability).** If in addition s ∈ QEC_N, then S ∈ QEC_K.

**Consequences.**

- **(a) PC-10969, part 1: yes.** For every N ≥ 2 the closure of ∪_K Δ_N^K is QEC_N. Each rational vector of QEC_N that is positive on all proper subsets is already a multiple of the coarse-graining of a *single* ray in some R_K.
- **(b) PC-10969, part 2.** A finite K_max(N) exists if and only if QEC_N is a rational polyhedral cone. QEC_N is known not to be polyhedral for N ≥ 20 (Peng) and N ≥ 16 (Physics Commons issue 3102, accepted as AI-checked). So, given those results, no K_max(N) exists for N ≥ 16. For 4 ≤ N ≤ 15 the question is equivalent to an open one.
- **(c) PC-10971: yes.** There are rays in R_K whose coarse-graining violates Ingleton's inequality. An explicit one has K = 85.
- **(d) PC-10973.** An extreme ray of Σ_N is a coarse-graining of a ray in some R_N′ if and only if it lies in QEC_N.
- **(e) Holographic cone.** Every extreme ray of the holographic entropy cone is a coarse-graining of an extreme ray of some SAC_N′ that is realized by a graph model. This is Conjecture (C2) of arXiv:2204.00075, called the weak form of the conjecture in arXiv:2412.15364. The tree-graph (strong) form is not addressed.

## Proof of Theorem 1

**S lies in SAC_K and extends s.** Write g_T(I) = s(T)+|I △ E_T|. Since |I^c △ E_{T^c}| = |I △ E_T|, S(I) = S(E∖I). For disjoint Y, Z and any T₁, T₂, put T = T₁ △ T₂. Then

s(T₁)+s(T₂) ≥ s(T₁∖T₂)+s(T₂∖T₁) ≥ s(T)

by weak monotonicity (SSA after purification) and SA, and |Y △ E_{T₁}| + |Z △ E_{T₂}| ≥ |(Y∪Z) △ E_T|. So S(Y)+S(Z) ≥ S(Y∪Z). Next, g_{T′}(E_T) = s(T′)+Σ_{X∈T△T′} s(X) ≥ s(T′)+s(T△T′) ≥ s(T), so S(E_T) = s(T). Finally S({i}) = 1 for every piece: T = ∅ gives 1, a proper T gives at least s(T) ≥ 2, and T = P gives |E|−1 ≥ 1.

**Every step is ±1.** All s(T) and all |E_T| are even, so S(I) ≡ |I| mod 2. S changes by at most 1 when one piece is added, hence by exactly +1 or −1.

**Every step is a saturated SA inequality.** Let i ∉ I.
- If S(I∪i) = S(I)+1 and I ≠ ∅, then S({i})+S(I) = S(I∪i).
- If S(I∪i) = S(I)−1 and I∪i ≠ E, then with J = E∖(I∪i), S({i})+S(J) = S({i}∪J), because S(J) = S(I∪i) and S({i}∪J) = S(I).

**The saturated equations have a one-dimensional solution space.** Let S′ (with S′(∅) = S′(E) = 0 and complement symmetry) satisfy every SA equation that S saturates. Put w_i = S′({i}). By the previous step, S′(I∪i)−S′(I) = ε(I,i) w_i, where ε(I,i) = S(I∪i)−S(I) = ±1. (For I = ∅ and I∪i = E this is the definition of w_i.)

Suppose S(I∪i) = S(I∪j) = S(I)+1 and S(I∪i∪j) = S(I), a *peak*. The two paths from I to I∪i∪j give w_i−w_j = w_j−w_i, so w_i = w_j. The same holds for a *valley*, S(I∪i) = S(I∪j) = S(I)−1 and S(I∪i∪j) = S(I).

Join i and j when they occur in a peak or valley, and let W be a connected component. Suppose W ≠ E, and take i ∈ W, j ∉ W. If ε(I,i) ≠ ε(I∪j,i) for some I, then equating the two paths,

ε(I,i)+ε(I∪i,j) = ε(I,j)+ε(I∪j,i),

forces ε(I,j) = ε(I,i) and ε(I∪i,j) = ε(I∪j,i) = −ε(I,i). That is a peak or a valley, a contradiction. So for i ∈ W, ε(I,i) depends only on I∩W. Building I up piece by piece gives S(I) = S(I∩W)+S(I∖W) for all I. For I = E this says 0 = S(W)+S(E∖W), so S(W) = 0. Then s(T) = 0 and W = E_T for some T, which must be ∅ or P. This contradicts W being proper and non-empty.

Hence all w_i are equal and S′ is a multiple of S. A nonzero element of a polyhedral cone whose saturated inequalities determine it up to a factor spans an extreme ray. ∎

## Proof of Theorem 2

It is enough to split one party at a time.

**Lemma.** Let s ∈ QEC_N, X ∈ P with s(X) > 0, m ≥ 2, c₁,…,c_m ≥ 0 with Σc_i = s(X), and c(I) = Σ_{i∈I}c_i. Replace X by X₁,…,X_m and set, for J ⊆ P∖X and I ⊆ {1,…,m},

s′(J ∪ X_I) = min[ s(J)+c(I), s(J∪X)+c(I^c) ].

Then s′ ∈ QEC_{N+m−1}.

Splitting all parties in turn with unit c_i gives exactly S: each step chooses whether X belongs to T. The full block keeps its entropies at each step, since s(J)+s(X) ≥ s(J∪X) and s(J∪X)+s(X) ≥ s(J).

*Proof.* s′ is continuous in c and QEC is closed, so we may take all c_i > 0 and assume

s(J)+c(I) ≠ s(J∪X)+c(I^c) for all J and all I other than ∅ and the full set. (∗)

For those two excluded I the claim is trivial. Fix a small δ > 0 and a pure state ρ on P with |S_ρ(T)−s(T)| ≤ δ for all T. Take n copies.

*Encoding.* Let Π_X be the typical projector on Xⁿ, of rank at most 2^{n(S_ρ(X)+δ)}. The normalized state Ψ = Π_X ρⁿ Π_X/Tr(·) is pure and tends to ρⁿ in trace norm. Embed the range of Π_X in K = K₁⊗…⊗K_m with log₂|K_i| = ⌈n(c_i+2δ)⌉. This is possible because Σ(c_i+2δ) ≥ s(X)+4δ. Apply a Haar random unitary U on K and give K_i to X_i.

*Decoupling.* Fix J and I and suppose s(J)+c(I) < s(J∪X)+c(I^c). Let Π_J, Π_{JX} be typical projectors for ρ_J and ρ_{JX}, and ω = Π_XΠ_JΠ_{JX} ρⁿ_{JX} Π_{JX}Π_JΠ_X. By gentle measurement ω is close to ρⁿ_{JX}, hence to Ψ_{JX}. Also Tr ω² ≤ 2^{−n(S_ρ(JX)−δ)}, and ω_J is supported on a space of dimension at most 2^{n(S_ρ(J)+δ)}. Write A = K_I, B = K_{I^c} and let π_A be the maximally mixed state. The Haar second moment gives

E Tr[(Tr_B UωU†)²] = a·Tr ω_J² + b·Tr ω², with a = |A|(|B|²−1)/(|A|²|B|²−1) ≤ 1/|A| and b = |B|(|A|²−1)/(|A|²|B|²−1) ≤ 1/|B|.

So E‖Tr_B UωU† − π_A⊗ω_J‖₂² ≤ Tr ω²/|B|, and by Cauchy–Schwarz on the support

E‖Tr_B UωU† − π_A⊗ω_J‖₁² ≤ (|A|/|B|)·2^{n(S_ρ(J)−S_ρ(JX)+2δ)}.

The exponent is n[c(I)−c(I^c)+s(J)−s(J∪X)+O(δ)]+O(1), which is negative and linear in n for small δ. So with high probability K_I J is close to π⊗Ψ_J. All dimensions are 2^{O(n)}, so Fannes' inequality gives S(K_I J)/n = s(J)+c(I)+O(δ)+o(1).

If the inequality in (∗) goes the other way, apply this to J′ = P∖(J∪X) and I^c, using s(J′) = s(J∪X) and s(J′∪X) = s(J). The global state is pure, so S(K_I J)/n = S(K_{I^c} J′)/n = s(J∪X)+c(I^c)+O(δ)+o(1).

There are finitely many pairs (J,I), so one U works for all of them. Thus vectors (1/n)·(entropy vector) come within O(δ) of s′. QEC is a closed cone; let δ → 0. ∎

No simultaneous smoothing of several marginals is needed, because each pair (J,I) uses its own ω and only the choice of U is shared.

## Proof of the consequences

**Density.** For T ⊆ P with |T| ≥ 2 let g_T be the entropy vector of a GHZ state on T: g_T(I) = 1 if I splits T, else 0. These vectors span the whole space. Indeed, let a be a symmetric functional, a(I) = a(I^c), with a(∅) = a(P) = 0, that vanishes on all g_T. Then Σ_I a(I) = 2Σ_{I⊇T}a(I) for all |T| ≥ 2. T = P gives Σ_I a(I) = 0, so Möbius inversion gives a(I) = 0 for |I| ≥ 2. Symmetry gives the same for |I| = 1, since N ≥ 2. So g = Σ_T g_T is an interior point of QEC_N, and for x ∈ QEC_N and η > 0 the point x+ηg is interior and positive on all proper subsets. Rational points of QEC_N that are positive on proper subsets are therefore dense in QEC_N.

**(a)** Multiply such a rational point by an integer to make it even and apply Theorems 1 and 2. The reverse inclusion holds because a coarse-graining of a vector in QEC_K lies in QEC_N.

**Zeros and null parties.** Let s span a rational extreme ray of QEC_N (or of Σ_N, or of the holographic cone). If s(T) = 0 then s(J) = s(J∩T)+s(J∖T) for all J, by SSA. So s is a sum over the minimal nonempty sets T_a with s(T_a) = 0 of the vectors s_a(J) = s(J∩T_a), and each s_a lies in the same cone. (For QEC_N take the marginal on T_a and give its purification to one party of T_a; this changes entropies by at most the vanishing entropy of T_a. For Σ_N restrict the inequalities. For graphs turn the terminals outside T_a into bulk vertices.) By extremality s = s_a for one a. Apply Theorems 1 and 2 to the parties in T_a, and give every other party one piece with zero entropy. Adding such a piece j keeps the ray extreme: S({j})+S(I) = S(I∪j) and S({j})+S(I∪j) = S(I) are both saturated (the second through the complement), and they force w_j = 0. So every rational extreme ray of QEC_N lies in some Δ_N^K. Adding null pieces also shows Δ_N^K ⊆ Δ_N^{K+1}.

**(b)** Each Δ_N^K is generated by finitely many rational vectors. If the chain stops at K_max then Δ_N^{K_max} is closed and equals QEC_N by (a), so QEC_N is rational polyhedral. Conversely, if QEC_N is rational polyhedral, its finitely many extreme rays all lie in one Δ_N^K.

**(c)** Existence follows from the density statement, because strict violation of Ingleton's inequality is an open condition and classical states can violate it. Explicit example: with parties A, B, C, D as bits 1, 2, 4, 8, the values of s on the sets 1,…,15 are

14, 14, 24, 16, 22, 22, 28, 16, 22, 22, 28, 30, 28, 28, 26.

Here s(A) = s(B) = 14, s(C) = s(D) = 16, s(0) = s(ABCD) = 26, so K+1 = 86. Ingleton's expression I(A:B|C)+I(A:B|D)+I(C:D)−I(A:B) equals −2. Membership in QEC_4: s = 12.24·v + Σ_i β_i g_i with β_i > 0.057, where v is the entropy vector of the classical state with bits C, D distributed as P(00) = P(11) = 7/20, P(01) = P(10) = 3/20, and A = C∧D, B = C∨D, and the g_i are 12 stabilizer entropy vectors. `submission/verify.py` proves this in rational and interval arithmetic. The value K = 85 is not claimed to be minimal.

**(d)** Σ_N is a rational polyhedral cone, so its extreme rays are rational. One that lies in QEC_N lifts by Theorems 1 and 2 and the paragraph on null parties. The converse is the closure of QEC under coarse-graining. This criterion does not say which extreme rays of Σ_N lie in QEC_N.

**(e)** The holographic cone is rational polyhedral and its extreme rays are realized by graphs with rational weights (arXiv:1505.07839, Proposition 7). Scale the weights to even integers. Turn every terminal X, including the purifier, into a bulk vertex and attach s(X) new terminals to it by edges of weight 1. A cut separating I from E∖I is fixed by the set T of old terminals on the side of I, and its least weight is s(T)+|I △ E_T|. So the new graph realizes S, and Theorem 1 applies.

## What is not settled

- Whether K_max(N) exists for 4 ≤ N ≤ 15.
- Which extreme rays of Σ_N are quantum-realizable, and the smallest possible K in (c).
- The strong (tree-graph) form of the holographic conjecture.

## Reproduce

    python submission/verify.py A      # or B, C, or no argument for all; Python 3 + numpy, under two minutes

- A: exact rank of all saturated SA equations for ten small cases with 6 to 12 pieces. The ray is extreme exactly when s is positive on proper subsets.
- B: exact certificate for the K = 85 example.
- C: random Clifford encodings of stabilizer states. The gap to the formula in Theorem 2 falls roughly like 1/(piece size). This is a numerical test, not part of the proof.

No official checking program exists for these problems.

## Sources

- T. He, V. E. Hubeny, M. Rota, *Inner bounding the quantum entropy cone with subadditivity and subsystem coarse grainings*, https://arxiv.org/abs/2312.04074
- T. He, V. E. Hubeny, M. Rota, *Algorithmic construction of SSA-compatible extreme rays of the subadditivity cone and the N=6 solution*, https://arxiv.org/abs/2412.15364
- S. Hernández-Cuenca, V. E. Hubeny, M. Rota, *The holographic entropy cone from marginal independence*, https://arxiv.org/abs/2204.00075
- N. Bao, S. Nezami, H. Ooguri, B. Stoica, J. Sully, M. Walter, *The Holographic Entropy Cone*, https://arxiv.org/abs/1505.07839
- X. Peng, *Nonpolyhedrality of the quantum entropy cone*, https://hexagonmath.org/pdf/2612.02058v1 (abstract and Theorem 1 read, proof not checked)
- Physics Commons issue 3102 (issue text read, proof not checked), https://github.com/OpenRSI-Foundation/physics-commons/issues/3102
- Related: Physics Commons issue 6916 gives an explicit K = 9 stabilizer example for the five-party hypergraph inequality (PC-10970), https://github.com/OpenRSI-Foundation/physics-commons/issues/6916

Typical projectors, gentle measurement, Fannes' inequality and the Haar second moment are used as textbook facts. Random-tensor constructions of this kind are known, for example for hypergraph min-cuts (Walter and Witteveen, arXiv:2002.12397, seen in search results only). Searches on 2026-12-25 of arXiv, the web and the Physics Commons issues found no earlier proof of (a), (c), (d) or (e). This is not an exhaustive review.

## Tools

Proof, code and text were produced by Claude Opus 5.6 in Claude Code. No independent human check has been made yet.
