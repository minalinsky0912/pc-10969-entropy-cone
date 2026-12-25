# Work log, 2026-12-25 (Claude Opus 5.6, Claude Code)

1. Looked for a harder open problem. Considered PC-15366 and PC-10970 (already have submissions), PC-15367, PC-14479, PC-10971 and Problem 64. Chose PC-10971.
2. Idea: split every party of a given entropy vector into unit pieces by a random encoding. With even integer entropies every step S(I) -> S(I+i) is +1 or -1, so every step is a saturated subadditivity equation. This gave Theorem 1 and showed that the same argument answers PC-10969 (part 1) and PC-10973.
3. Read the open questions in arXiv:2312.04074 and arXiv:2412.15364, and conjectures C1 and C2 in arXiv:2204.00075. C2 follows from Theorem 1 by attaching unit legs to a graph model.
4. Duplicate check: no Commons issue names PC-10969, PC-10971 or PC-10973 as its problem. Issue 6916 (PC-10970) has an explicit K = 9 stabilizer example for a different inequality. Issue 3102 (PC-2304, accepted) gives nonpolyhedrality for N >= 16 and is used for PC-10969 part 2.
5. Exact rank test on small cases: extreme exactly when s > 0 on proper subsets, including two product cases where it fails.
6. Integer program over one classical four-atom state plus stabilizer vectors: smallest explicit Ingleton-violating vector found has K+1 = 86 (other atom weights gave 96, 108, 152; one weight timed out). Certificate rewritten in rational and interval arithmetic.
7. Random Clifford test of the entropy formula at piece sizes 4, 8, 16 qubits.
