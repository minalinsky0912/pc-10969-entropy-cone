"""Checks for the note on PC-10969 / PC-10971 / PC-10973.  Python 3 + numpy.   usage: verify.py [A|B|C]  (default: all)
A exact : for small integer vectors s, the split vector S satisfies SA and its tight SA equations have a one-dimensional
          solution space exactly when s(T) > 0 for every proper nonempty T (rank over a prime field, full enumeration)
B exact : the explicit K = 85 example: s is in the closed four-party quantum entropy cone (rational + interval arithmetic),
          Ingleton(s) = -2, and the split vector is an extreme ray (all 86 pieces linked by "peak" squares)
C test  : random Clifford encodings of stabilizer states approach the min formula of Lemma 2
"""
import sys, random
from fractions import Fraction as F
from decimal import Decimal, getcontext
import numpy as np
pop = lambda x: bin(x).count('1')

def split(s, p):
    """S(I) = min_T s(T) + |I xor E_T|, party x split into s({x}) unit pieces"""
    m = [s[1 << x] for x in range(p)]; off = [sum(m[:x]) for x in range(p)]; M = sum(m)
    E = [((1 << m[x])-1) << off[x] for x in range(p)]; ET = [sum(E[x] for x in range(p) if T >> x & 1) for T in range(1 << p)]
    return [min(s[T]+pop(I ^ ET[T]) for T in range(1 << p)) for I in range(1 << M)], M, ET

def ghz(T, p): return [int(0 < pop(I & T) < pop(T)) for I in range(1 << p)]

def tight_rank(S, M, q):
    full = (1 << M)-1; col = lambda I: (full ^ I if I & 1 else I)//2-1; piv = {}; dim = (1 << (M-1))-1
    for Y in range(1, full):
        R = full ^ Y; Z = R
        while Z:
            if Y < Z and Y | Z != full:
                d = S[Y]+S[Z]-S[Y | Z]; assert d >= 0
                if d == 0 and len(piv) < dim:
                    row = {}
                    for c, v in ((col(Y), 1), (col(Z), 1), (col(Y | Z), -1)): row[c] = row.get(c, 0)+v
                    row = {c: v % q for c, v in row.items() if v % q}
                    while row:
                        c = min(row)
                        if c not in piv:
                            iv = pow(row[c], -1, q); piv[c] = {k: v*iv % q for k, v in row.items()}; break
                        f = row[c]
                        for k, v in piv[c].items():
                            nv = (row.get(k, 0)-f*v) % q
                            if nv: row[k] = nv
                            else: row.pop(k, None)
            Z = (Z-1) & R
    return len(piv), dim

def partA():
    cases = [(3, [7]), (3, [3, 6]), (3, [3, 5, 6]), (3, [7, 3]), (4, [15]), (4, [7, 12]), (4, [3, 6, 12]), (4, [3, 12]), (4, [5, 10]), (5, [31])]
    for p, Ts in cases:
        s = [0]*(1 << p)
        for T in Ts: s = [a+2*b for a, b in zip(s, ghz(T, p))]
        S, M, ET = split(s, p); assert all(S[ET[T]] == s[T] for T in range(1 << p)) and all(S[1 << i] == 1 for i in range(M))
        r, dim = tight_rank(S, M, 1000003); conn = min(s[1:-1]) > 0
        assert (r == dim-1) == conn     # rank mod q <= rank over Q <= dim-1, so equality proves extremality
        print(f'A parties={p} GHZ sets={Ts} pieces={M} s>0 on proper subsets: {conn}; tight rank {r} of {dim}; extreme ray: {r == dim-1}', flush=True)

# ---------------------------------------------------------------- part B
s4 = [0, 14, 14, 24, 16, 22, 22, 28, 16, 22, 22, 28, 30, 28, 28, 26]     # index bits: A=1 B=2 C=4 D=8 ; purifier 0 = bit 16
s5 = s4+[s4[15 ^ (I & 15)] for I in range(16, 32)]
ALPHA = F(1224, 100)
GRAPHS = [([0,1,2,3,4,4],[(2,5),(3,4)]), ([0,1,2,3,4],[(1,3),(2,4)]), ([0,1,2,3,4,2,2],[(0,2),(0,4),(0,5),(0,6),(2,6),(4,6)]), None,
 ([0,1,2,3,4,3,3],[(0,1),(0,3),(0,5),(0,6),(1,5),(1,6),(4,5)]), ([0,1,2,3,4,3],[(0,1),(0,2),(0,4),(0,5),(1,3),(1,4),(1,5),(2,5),(4,5)]),
 ([0,1,2,3,4,3,4],[(0,2),(0,3),(0,4),(0,6),(1,3),(1,5),(2,4),(2,5),(3,4),(3,6),(4,6)]), ([0,1,2,3,4,2],[(0,1),(0,2),(0,3),(0,5),(1,2),(1,3),(1,4),(2,3),(2,5),(3,4)]),
 ([0,1,2,3,4,2,4],[(0,2),(0,5),(1,2),(1,6),(2,4),(2,5),(2,6),(3,4),(3,6)]), ([0,1,2,3,4,2],[(0,4),(0,5),(1,2),(1,3),(1,5),(3,4),(4,5)]),
 ([0,1,2,3,4,2],[(0,3),(1,3),(1,4),(1,5),(2,3),(2,4),(2,5),(3,4)]), ([0,1,2,3,4,2,2],[(0,3),(0,4),(0,6),(1,2),(1,5),(1,6),(2,5),(4,5),(5,6)])]

def gf2rank(rows):
    piv = {}
    for x in rows:
        while x:
            h = x.bit_length()
            if h in piv: x ^= piv[h]
            else: piv[h] = x; break
    return len(piv)

def graph_vec(own, edges):       # entropies of a graph state: cut rank over GF(2); vertex v belongs to party own[v]
    out = []
    for I in range(16):
        a = [v for v in range(len(own)) if I >> own[v] & 1]
        out.append(gf2rank([sum(1 << w for w in range(len(own)) if not I >> own[w] & 1 and ((v, w) in edges or (w, v) in edges)) for v in a]))
    return out

def solve_exact(cols, rhs):      # unique exact solution of sum x_i cols[i] = rhs, or assertion error
    n = len(cols); M = [[F(c[r]) for c in cols]+[F(rhs[r])] for r in range(len(rhs))]; r = 0
    for c in range(n):
        p = next(i for i in range(r, len(M)) if M[i][c] != 0); M[r], M[p] = M[p], M[r]; M[r] = [x/M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: M[i] = [x-M[i][c]*y for x, y in zip(M[i], M[r])]
        r += 1
    assert all(M[i][n] == 0 for i in range(r, len(M))); return [M[i][n] for i in range(n)]

def ingleton(s):
    I = lambda x, y, z=0: s[x | z]+s[y | z]-s[x | y | z]-s[z]
    return I(1, 2, 4)+I(1, 2, 8)+I(4, 8)-I(1, 2)

def partB():
    # classical state: c,d bits with P(00)=P(11)=7/20, P(01)=P(10)=3/20 ; A = c and d, B = c or d, C = c, D = d
    pr = {(0, 0): F(7, 20), (1, 1): F(7, 20), (0, 1): F(3, 20), (1, 0): F(3, 20)}
    # -log2 of each marginal weight, written as u0 + u1*x + u2*y + u3*z with x=-log2(7/20), y=-log2(3/20), z=-log2(13/20)
    lg = {F(1): (0,0,0,0), F(1, 2): (1,0,0,0), F(7, 20): (0,1,0,0), F(3, 20): (0,0,1,0), F(3, 10): (-1,0,1,0), F(13, 20): (0,0,0,1)}
    v = [[F(0)]*16 for _ in range(4)]
    for I in range(16):
        q = {}
        for (c, d), w in pr.items():
            t = (c & d, c | d, c, d); k = tuple(t[i] for i in range(4) if I >> i & 1); q[k] = q.get(k, 0)+w
        for w in q.values():
            for j in range(4): v[j][I] += w*lg[w][j]
    getcontext().prec = 50; two = Decimal(2).ln(); eps = F(1, 10**35)
    val = [F(1)]+[F(-(Decimal(a)/Decimal(20)).ln()/two) for a in (7, 3, 13)]
    iv = [(F(1), F(1))]+[(x-eps, x+eps) for x in val[1:]]
    gens = [graph_vec(*g) if g else ghz(31, 5)[:16] for g in GRAPHS]
    bs = solve_exact(gens, s4); bv = [solve_exact(gens, v[j]) for j in range(4)]          # exact linear identities
    low = []
    for i in range(len(gens)):
        hi = sum(max(bv[j][i]*iv[j][0], bv[j][i]*iv[j][1]) for j in range(4)); low.append(bs[i]-ALPHA*hi)
    assert min(low) > 0
    print('B s = 12.24*v + sum beta_i g_i with 12 stabilizer vectors, smallest beta >= %.6f' % float(min(low)))
    assert ingleton(s5) == -2 and all(x % 2 == 0 for x in s5) and min(s5[1:31]) > 0
    m = [s5[1 << x] for x in range(5)]; print('B Ingleton(s) =', ingleton(s5), ' pieces per party', m, ' K+1 =', sum(m))
    # split vector on count vectors (n_A,...,n_0); peaks: S(I+i)=S(I+j)=S(I)+1, S(I+i+j)=S(I)
    n = np.indices([x+1 for x in m], dtype=np.int16); S = np.full(n.shape[1:], 999, np.int16)
    for T in range(32): S = np.minimum(S, s5[T]+sum((m[x]-n[x]) if T >> x & 1 else n[x] for x in range(5)))
    for T in range(32): assert S[tuple(m[x] if T >> x & 1 else 0 for x in range(5))] == s5[T]
    link = {}
    for x in range(5):
        for y in range(x, 5):
            def sh(a, b):                                                                  # S at I + a*e_x + b*e_y
                sl = []
                for z in range(5):
                    top = (z == x)+(z == y); o = a*(z == x)+b*(z == y); sl.append(slice(o, m[z]+1-top+o))
                return S[tuple(sl)]
            link[x, y] = bool(np.any((sh(1, 0) == sh(0, 0)+1) & (sh(0, 1) == sh(0, 0)+1) & (sh(1, 1) == sh(0, 0))))
    print('B peak squares exist for party pairs:', link); assert all(link[x, x] for x in range(5)) and all(link[0, y] or any(link[tuple(sorted((0, z)))] and link[tuple(sorted((z, y)))] for z in range(1, 5)) for y in range(1, 5))
    print('B all 86 pieces are linked, so the K = 85 split vector is an extreme ray of SAC_85')

# ---------------------------------------------------------------- part C
def partC():
    rng = random.Random(7)
    for p, Ts in ((3, [7]), (4, [15]), (3, [3, 6])):
        for r in (4, 8, 16):
            s = [0]*(1 << p)
            for T in Ts: s = [a+2*b for a, b in zip(s, ghz(T, p))]
            S, M, _ = split(s, p); nq = [r*s[1 << x] for x in range(p)]; off = [sum(nq[:x]) for x in range(p)]; Q = sum(nq); nxt = off[:]; gens = []
            for T in Ts:
                for _ in range(2*r):
                    qs = []
                    for x in range(p):
                        if T >> x & 1: qs.append(nxt[x]); nxt[x] += 1
                    gens.append(sum(1 << 2*q for q in qs)); gens += [(2 << 2*a) ^ (2 << 2*b) for a, b in zip(qs, qs[1:])]
            ev = sum(1 << 2*q for q in range(Q)); sy = lambda a, b: (pop(a & ev & (b >> 1))+pop((a >> 1) & ev & b)) & 1
            for x in range(p):
                for _ in range(4*nq[x]+20):
                    t = rng.getrandbits(2*nq[x]) << 2*off[x]; gens = [g ^ t if sy(g, t) else g for g in gens]
            worst = 0
            for I in range(2, 1 << M, 2):
                k = sum(((1 << 2*r)-1) << 2*r*i for i in range(M) if I >> i & 1); d = S[I]-(gf2rank([g & k for g in gens])-r*pop(I))/r
                assert d >= 0; worst = max(worst, d)
            assert worst <= 4/r
            print(f'C parties={p} GHZ sets={Ts} piece size={r} qubits: largest gap to the min formula {worst:.4f}', flush=True)

if __name__ == '__main__':
    w = sys.argv[1:] or ['A', 'B', 'C']
    for k in w: {'A': partA, 'B': partB, 'C': partC}[k]()
    print('ALL CHECKS PASSED:', *w)
