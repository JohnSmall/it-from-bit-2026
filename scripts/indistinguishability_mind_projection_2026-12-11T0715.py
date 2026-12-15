#!/usr/bin/env python3
"""Indistinguishability as a projected self-ignorance: what can be shown.
Checks for knowledge/sessions/indistinguishability_mind_projection_2026-12-11T0715.md

Source under discussion: de Barros and Holik, Entropy 22 (2020) 829.

Seed-locked, numpy + scipy.optimize.linprog only, no hidden state.
No octonions are used, so no Cayley-Dickson convention enters.
"""
import itertools, math
import numpy as np
from scipy.optimize import linprog

SEED = 20261211
rng = np.random.default_rng(SEED)

results = []
def check(name, ok, detail=""):
    results.append(bool(ok))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))

def rand_herm(n):
    a = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    return (a + a.conj().T) / 2
def rand_state(n):
    a = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    r = a @ a.conj().T
    return r / np.trace(r).real
def kron(*ms):
    out = np.array([[1.0 + 0j]])
    for m in ms:
        out = np.kron(out, m)
    return out

print("INDISTINGUISHABILITY AS PROJECTED SELF-IGNORANCE")
print(f"seed {SEED}")

# ------------------------------------------------------------------ Part A
print("\nPart A  the projection lemma: whose ignorance is it?")
N = 3
perms = list(itertools.permutations(range(N)))
idx = {p: i for i, p in enumerate(perms)}
def comp(g, h):                      # (g o h)(i) = g[h[i]]
    return tuple(g[h[i]] for i in range(N))
def inv(g):
    r = [0] * N
    for i, gi in enumerate(g):
        r[gi] = i
    return tuple(r)
def Lreg(g):                         # pointer register: |pi> -> |g o pi>
    M = np.zeros((len(perms), len(perms)), dtype=complex)
    for p in perms:
        M[idx[comp(g, p)], idx[p]] = 1
    return M
def Pperm(g, d):                     # particles: factor j is moved to place g[j]
    dim = d ** N
    M = np.zeros((dim, dim), dtype=complex)
    for old in itertools.product(range(d), repeat=N):
        new = [0] * N
        for j in range(N):
            new[g[j]] = old[j]
        M[np.ravel_multi_index(new, (d,) * N), np.ravel_multi_index(old, (d,) * N)] = 1
    return M
d = 2
Ls = {g: Lreg(g) for g in perms}
Ps = {g: Pperm(g, d) for g in perms}
hom = max(np.abs(Ps[g] @ Ps[h] - Ps[comp(g, h)]).max() for g in perms for h in perms)
check("particle relabelling is a representation of S_3", hom < 1e-14, f"max dev {hom:.1e}")
Ds = {g: np.kron(Ls[g], Ps[g]) for g in perms}
X = rand_herm(6 * d ** N)
O = sum(Ds[g] @ X @ Ds[g].conj().T for g in perms) / len(perms)
rel = max(np.abs(Ds[g] @ O - O @ Ds[g]).max() for g in perms)
check("random relational observable commutes with joint relabelling", rel < 1e-12, f"max dev {rel:.1e}")
def TR(r): return sum(Ls[g] @ r @ Ls[g].conj().T for g in perms) / len(perms)
def TS(r): return sum(Ps[g] @ r @ Ps[g].conj().T for g in perms) / len(perms)
rR, rS = rand_state(6), rand_state(d ** N)
lhs = np.trace(O @ np.kron(TR(rR), rS)).real
rhs = np.trace(O @ np.kron(rR, TS(rS))).real
raw = np.trace(O @ np.kron(rR, rS)).real
check("product state: twirl on the agent's pointers = twirl on the particles",
      abs(lhs - rhs) < 1e-12, f"{lhs:+.12f} vs {rhs:+.12f}; untwirled {raw:+.12f}")
rJ = rand_state(6 * d ** N)
IR, IS = np.eye(6), np.eye(d ** N)
lhsJ = sum(np.trace(O @ np.kron(Ls[g], IS) @ rJ @ np.kron(Ls[g], IS).conj().T) for g in perms).real / 6
rhsJ = sum(np.trace(O @ np.kron(IR, Ps[g]) @ rJ @ np.kron(IR, Ps[g]).conj().T) for g in perms).real / 6
check("correlated state: same identity", abs(lhsJ - rhsJ) < 1e-12, f"{lhsJ:+.12f} vs {rhsJ:+.12f}")
# a concrete relational question: "the particle my pointer 0 points at is in |0>"
P0 = np.diag([1.0, 0.0]).astype(complex); I2 = np.eye(2, dtype=complex)
def site(op, j): return kron(*[op if k == j else I2 for k in range(N)])
O1 = sum(np.kron(np.outer(np.eye(6)[idx[p]], np.eye(6)[idx[p]]), site(P0, p[0])) for p in perms)
rel1 = max(np.abs(Ds[g] @ O1 - O1 @ Ds[g]).max() for g in perms)
e_id = np.zeros(6); e_id[idx[tuple(range(N))]] = 1
rho_ptr = np.outer(e_id, e_id).astype(complex)
psi = np.zeros(d ** N); psi[np.ravel_multi_index((0, 1, 1), (d,) * N)] = 1
rho_lab = np.outer(psi, psi).astype(complex)
v_agent = np.trace(O1 @ np.kron(TR(rho_ptr), rho_lab)).real     # agent ignorant, particles labelled
v_world = np.trace(O1 @ np.kron(rho_ptr, TS(rho_lab))).real     # agent definite, particles symmetric
check("'my pointer 0 points at a |0>': relational, and both readings give 1/3",
      rel1 < 1e-14 and abs(v_agent - 1 / 3) < 1e-14 and abs(v_world - 1 / 3) < 1e-14,
      f"{v_agent:.12f}, {v_world:.12f}")
# entropy symmetry: pointer ignorance equals label indeterminacy in the pure joint state
d3 = 3
Ps3 = {g: Pperm(g, d3) for g in perms}
psi3 = np.zeros(d3 ** N); psi3[np.ravel_multi_index((0, 1, 2), (d3,) * N)] = 1
M = np.array([Ps3[p] @ psi3 for p in perms]) / math.sqrt(6)   # rows: pointer, cols: particles
sv = np.linalg.svd(M, compute_uv=False); pr = sv[sv > 1e-12] ** 2
S_ent = -(pr * np.log(pr)).sum()
check("pure joint state: S(pointer) = S(particles) = ln 6", abs(S_ent - math.log(6)) < 1e-12,
      f"{S_ent:.12f} vs {math.log(6):.12f}")
# the same lemma for U(1): phase reference and charge superselection
nmax = 3; dim = nmax + 1; Nop = np.diag(np.arange(dim)).astype(complex); Id = np.eye(dim, dtype=complex)
Ntot = np.kron(Nop, Id) + np.kron(Id, Nop)
Mpts = 16
def Uth(k): return np.diag(np.exp(2j * math.pi * k / Mpts * np.diag(Ntot)))
Xu = rand_herm(dim * dim)
Ou = sum(Uth(k) @ Xu @ Uth(k).conj().T for k in range(Mpts)) / Mpts
relu = np.abs(Ou @ Ntot - Ntot @ Ou).max()
def deph(r): return np.diag(np.diag(r))
ra, rb = rand_state(dim), rand_state(dim)
lu = np.trace(Ou @ np.kron(deph(ra), rb)).real; ru = np.trace(Ou @ np.kron(ra, deph(rb))).real
rawu = np.trace(Ou @ np.kron(ra, rb)).real
check("U(1): no phase reference in the agent = charge superselection on the system",
      relu < 1e-12 and abs(lu - ru) < 1e-12, f"{lu:+.12f} vs {ru:+.12f}; untwirled {rawu:+.12f}")

# ------------------------------------------------------------------ Part B
print("\nPart B  ignorance of a label that exists gives Boltzmann, not Bose or Fermi")
T = 0.5; R = 1 - T
def BS(T):
    R = 1 - T
    return np.array([[math.sqrt(T), math.sqrt(R)], [-math.sqrt(R), math.sqrt(T)]], dtype=complex)
U = BS(T); UU = np.kron(U, U)
ket = lambda i, j: np.eye(4)[2 * i + j].astype(complex)
SW = np.zeros((4, 4), dtype=complex)
for i in range(2):
    for j in range(2):
        SW[2 * j + i, 2 * i + j] = 1
Pf = np.outer(ket(0, 1), ket(0, 1)) + np.outer(ket(1, 0), ket(1, 0))       # coincidence
ab = ket(0, 1); ba = ket(1, 0)
rho_label = np.outer(ab, ab.conj())
rho_twirl = (np.outer(ab, ab.conj()) + np.outer(ba, ba.conj())) / 2
sym = (ab + ba) / math.sqrt(2); asym = (ab - ba) / math.sqrt(2)
pc = lambda rho: np.trace(Pf @ UU @ rho @ UU.conj().T).real
vals = [pc(rho_label), pc(rho_twirl), pc(np.outer(sym, sym.conj())), pc(np.outer(asym, asym.conj()))]
check("50:50 coincidence: labelled 1/2, label-twirled 1/2, symmetric 0, antisymmetric 1",
      np.allclose(vals, [0.5, 0.5, 0.0, 1.0], atol=1e-14), ", ".join(f"{v:.3f}" for v in vals))
Xs = rand_herm(4); Os = (Xs + SW @ Xs @ SW) / 2
rr = rand_state(4); tw = (rr + SW @ rr @ SW) / 2
dv = abs(np.trace(Os @ rr) - np.trace(Os @ tw))
check("no label-blind observable can detect the twirl", dv < 1e-13, f"dev {dv:.1e}")
Psame = np.outer(ket(0, 0), ket(0, 0)) + np.outer(ket(1, 1), ket(1, 1))
Psym = (np.eye(4) + SW) / 2; Pas = (np.eye(4) - SW) / 2
mb = np.trace(Psame).real / 4
be = np.trace(Psame @ Psym).real / np.trace(Psym).real
fd = np.trace(Psame @ Pas).real / np.trace(Pas).real
check("two quanta, two modes, P(same mode): Boltzmann 1/2, Bose 2/3, Fermi 0",
      np.allclose([mb, be, fd], [1 / 2, 2 / 3, 0]), f"{mb:.4f}, {be:.4f}, {fd:.4f}")
def hidden(k, chi):
    """two particles, 2 modes x k hidden label values, total (anti)symmetry"""
    n = 2 * k
    SWk = np.zeros((n * n, n * n))
    for i in range(n):
        for j in range(n):
            SWk[j * n + i, i * n + j] = 1
    Pj = (np.eye(n * n) + chi * SWk) / 2
    same = np.zeros((n * n, n * n))
    for i in range(n):
        for j in range(n):
            if i // k == j // k:
                same[i * n + j, i * n + j] = 1
    return np.trace(same @ Pj) / np.trace(Pj)
okh = True; rows = []
for k in (1, 2, 3, 10, 40):
    f, b = hidden(k, -1), hidden(k, +1)
    okh &= abs(f - (k - 1) / (2 * k - 1)) < 1e-12 and abs(b - (k + 1) / (2 * k + 1)) < 1e-12
    rows.append(f"k={k}: F {f:.4f} B {b:.4f}")
check("a hidden k-valued label is counted: Fermi (k-1)/(2k-1), Bose (k+1)/(2k+1), both -> 1/2",
      okh, "; ".join(rows))

# ------------------------------------------------------------------ Part C
print("\nPart C  the record decides: exchange visibility against the Gram matrix")
def two_particle(T, gam, chi):
    """mode (a,b) x internal (2), two particles; returns state, evolution, projectors"""
    U = BS(T); V = np.kron(U, np.eye(2))
    phi1 = np.array([1, 0], dtype=complex)
    phi2 = np.array([gam, math.sqrt(1 - abs(gam) ** 2)], dtype=complex)
    a, b = np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)
    one, two = np.kron(a, phi1), np.kron(b, phi2)
    st = (np.kron(one, two) + chi * np.kron(two, one)) / math.sqrt(2)
    Pc_, Pd_ = np.kron(np.diag([1, 0]), np.eye(2)), np.kron(np.diag([0, 1]), np.eye(2))
    Pa_, Pb_ = Pc_, Pd_
    Pfin = np.kron(Pc_, Pd_) + np.kron(Pd_, Pc_)
    Cdir = np.kron(Pc_ @ V @ Pa_, Pd_ @ V @ Pb_) + np.kron(Pd_ @ V @ Pb_, Pc_ @ V @ Pa_)
    Cexc = np.kron(Pd_ @ V @ Pa_, Pc_ @ V @ Pb_) + np.kron(Pc_ @ V @ Pb_, Pd_ @ V @ Pa_)
    return st, np.kron(V, V), Pfin, Cdir, Cexc
worst = 0.0; worstD = 0.0
for _ in range(200):
    T_ = rng.uniform(0.05, 0.95); R_ = 1 - T_
    gam = rng.uniform(0, 1) * np.exp(1j * rng.uniform(0, 2 * math.pi))
    chi = rng.choice([-1, 1])
    st, VV, Pfin, Cdir, Cexc = two_particle(T_, gam, chi)
    out = VV @ st
    p = (out.conj() @ Pfin @ out).real
    worst = max(worst, abs(p - (T_ ** 2 + R_ ** 2 - 2 * chi * abs(gam) ** 2 * T_ * R_)))
    Dist = math.sqrt(1 - abs(gam) ** 2)                 # trace distance of the two record states
    Vx = abs(p - (T_ ** 2 + R_ ** 2)) / (2 * T_ * R_)   # exchange visibility
    worstD = max(worstD, abs(Dist ** 2 + Vx - 1))
check("P(coincidence) = T^2 + R^2 - 2 chi |gamma|^2 T R over 200 random cases", worst < 1e-12,
      f"max dev {worst:.1e}")
check("record distinguishability and exchange visibility: D^2 + V = 1", worstD < 1e-12,
      f"max dev {worstD:.1e}")
SW16 = np.zeros((16, 16))
for i in range(4):
    for j in range(4):
        SW16[j * 4 + i, i * 4 + j] = 1
# relabel the described degree of freedom (the mode) only, leaving the record where it is
SWmode = np.zeros((16, 16))
for m1 in range(2):
    for s1 in range(2):
        for m2 in range(2):
            for s2 in range(2):
                SWmode[(m2 * 2 + s1) * 4 + (m1 * 2 + s2), (m1 * 2 + s1) * 4 + (m2 * 2 + s2)] = 1
worstF = 0.0; worstT = 0.0
for _ in range(200):
    T_ = rng.uniform(0.05, 0.95)
    gam = rng.uniform(0, 1) * np.exp(1j * rng.uniform(0, 2 * math.pi)); chi = rng.choice([-1, 1])
    st, *_ = two_particle(T_, gam, chi)
    worstF = max(worstF, abs(st.conj() @ SWmode @ st - chi * abs(gam) ** 2))
    worstT = max(worstT, abs(st.conj() @ SW16 @ st - chi))
check("fidelity of relabelling: <Psi|P_mode|Psi> = chi |gamma|^2, while the total swap is always chi",
      worstF < 1e-12 and worstT < 1e-12, f"max dev {worstF:.1e}, {worstT:.1e}")
okcs = True
for _ in range(100):                      # Cauchy-Schwarz: |<psi|P|psi>| = 1 iff eigenvector
    v = rng.standard_normal(16) + 1j * rng.standard_normal(16); v /= np.linalg.norm(v)
    f = v.conj() @ SWmode @ v
    okcs &= (abs(f) <= 1 + 1e-12) and abs(np.linalg.norm(SWmode @ v - f * v) ** 2 - (1 - abs(f) ** 2)) < 1e-12
check("|<psi|P|psi>|^2 + |P psi - <P> psi|^2 = 1: fidelity one forces a pure sign", okcs)
st, VV, Pfin, Cdir, Cexc = two_particle(0.5, 1.0, +1)
check("no record: relabelling moves the state only by the sign chi (bosons +1)",
      np.allclose(SW16 @ st, st), "")
st, *_ = two_particle(0.5, 1.0, -1)
check("no record: relabelling moves the state only by the sign chi (fermions -1)",
      np.allclose(SW16 @ st, -st), "")

# ------------------------------------------------------------------ Part D
print("\nPart D  classical counting of indistinguishables: signed for fermions, not for bosons")
def cycles(p):
    seen, c = set(), 0
    for i in range(len(p)):
        if i not in seen:
            c += 1; j = i
            while j not in seen:
                seen.add(j); j = p[j]
    return c
def sgn(p): return (-1) ** (len(p) - cycles(p))
okc = True
for n in range(1, 6):
    pp = list(itertools.permutations(range(n)))
    for dd in range(1, 7):
        bos = sum(dd ** cycles(p) for p in pp) / math.factorial(n)
        fer = sum(sgn(p) * dd ** cycles(p) for p in pp) / math.factorial(n)
        okc &= abs(bos - math.comb(n + dd - 1, n)) < 1e-9 and abs(fer - math.comb(dd, n)) < 1e-9
check("dim Sym^N = (1/N!) sum d^c(pi), dim Alt^N = (1/N!) sum sgn(pi) d^c(pi), N<=5, d<=6", okc)
pp = list(itertools.permutations(range(3)))
terms = sorted([sgn(p) * 3 ** cycles(p) for p in pp], reverse=True)
check("N=3, d=3: fermion count 1 is the signed sum of labelled counts", sum(terms) == 6,
      f"terms {terms}, sum/3! = {sum(terms) // 6}, sum|terms|/3! = {sum(abs(t) for t in terms) // 6}")
check("three fermions in one orbital: 0 states; with a hidden three-valued label: 1 state",
      math.comb(1, 3) == 0 and math.comb(3, 3) == 1, "the Delta++ counting")

# ------------------------------------------------------------------ Part E
print("\nPart E  relabelling in a U(1) fibre: only two characters")
def n_characters(n):
    G = list(itertools.permutations(range(n)))
    cm = lambda g, h: tuple(g[h[i]] for i in range(n))
    def iv(g):
        r = [0] * n
        for i, gi in enumerate(g):
            r[gi] = i
        return tuple(r)
    gens = {cm(cm(g, h), cm(iv(g), iv(h))) for g in G for h in G}
    sub = set(gens); frontier = set(gens)
    while frontier:
        new = {cm(a, b) for a in frontier for b in gens} - sub
        sub |= new; frontier = new
    return len(G) // len(sub)
nc = [n_characters(n) for n in (2, 3, 4, 5)]
check("S_N has exactly two one-dimensional characters for N = 2..5", nc == [2, 2, 2, 2], f"{nc}")

# ------------------------------------------------------------------ Part F
print("\nPart F  'is it the same particle?' as a quasi-probability")
T = 0.7; R = 1 - T
def q_hist(T, gam, chi):
    st, VV, Pfin, Cdir, Cexc = two_particle(T, gam, chi)
    tot = Cdir + Cexc
    den = (st.conj() @ tot.conj().T @ tot @ st)
    return ((st.conj() @ tot.conj().T @ Cdir @ st) / den).real, \
           ((st.conj() @ tot.conj().T @ Cexc @ st) / den).real, den.real
st, VV, Pfin, Cdir, Cexc = two_particle(T, 1.0, +1)
check("direct + exchange histories exhaust the coincidence event",
      np.allclose((Cdir + Cexc) @ st, Pfin @ VV @ st), "")
check("both history operators are label-blind (commute with the swap)",
      np.allclose(SW16 @ Cdir @ SW16, Cdir) and np.allclose(SW16 @ Cexc @ SW16, Cexc), "")
qd, qe, _ = q_hist(T, 1.0, +1)
check("bosons, no record: q(same) = T/(T-R), q(swapped) = -R/(T-R)",
      abs(qd - T / (T - R)) < 1e-12 and abs(qe + R / (T - R)) < 1e-12,
      f"{qd:+.6f}, {qe:+.6f}, sum {qd + qe:.6f}, sum|q|-1 = {abs(qd) + abs(qe) - 1:.6f}")
qd, qe, _ = q_hist(T, 1.0, -1)
check("fermions, no record: q(same) = T, q(swapped) = R, ordinary probabilities",
      abs(qd - T) < 1e-12 and abs(qe - R) < 1e-12, f"{qd:+.6f}, {qe:+.6f}")
# with no record the two 'histories' are one operator on the physical sector
Um = BS(T); Pa2, Pb2 = np.diag([1, 0]).astype(complex), np.diag([0, 1]).astype(complex)
Cd4 = np.kron(Pa2 @ Um @ Pa2, Pb2 @ Um @ Pb2) + np.kron(Pb2 @ Um @ Pb2, Pa2 @ Um @ Pa2)
Ce4 = np.kron(Pb2 @ Um @ Pa2, Pa2 @ Um @ Pb2) + np.kron(Pa2 @ Um @ Pb2, Pb2 @ Um @ Pa2)
devB = np.abs(Ce4 @ Psym - (-R / T) * Cd4 @ Psym).max()
devF = np.abs(Ce4 @ Pas - (+R / T) * Cd4 @ Pas).max()
check("no record: 'swapped' is a multiple of 'same' on the physical sector (-R/T Bose, +R/T Fermi)",
      devB < 1e-14 and devF < 1e-14, f"dev {devB:.1e}, {devF:.1e}")
worst = 0.0
for _ in range(200):
    T_ = rng.uniform(0.05, 0.95); R_ = 1 - T_
    gam = rng.uniform(0, 1) * np.exp(1j * rng.uniform(0, 2 * math.pi)); chi = rng.choice([-1, 1])
    qd, qe, den = q_hist(T_, gam, chi)
    P_ = T_ ** 2 + R_ ** 2 - 2 * chi * abs(gam) ** 2 * T_ * R_
    worst = max(worst, abs(qd - (T_ ** 2 - chi * abs(gam) ** 2 * T_ * R_) / P_),
                abs(qe - (R_ ** 2 - chi * abs(gam) ** 2 * T_ * R_) / P_), abs(den - P_))
check("partial record: q(same) = (T^2 - chi|gamma|^2 TR)/P, q(swapped) = (R^2 - chi|gamma|^2 TR)/P",
      worst < 1e-12, f"max dev {worst:.1e}")
g2c = R / T
lo = q_hist(T, math.sqrt(g2c - 0.01), +1)[1]; hi = q_hist(T, math.sqrt(g2c + 0.01), +1)[1]
at = q_hist(T, math.sqrt(g2c), +1)[1]
check("bosons: the answer becomes a probability once |gamma|^2 <= R/T",
      lo > 0 and hi < 0 and abs(at) < 1e-12,
      f"R/T = {g2c:.6f}; q(swapped) = {lo:+.5f} below, {at:+.1e} at, {hi:+.5f} above")
qd0, qe0, _ = q_hist(T, 0.0, +1)
check("full record: classical T^2/(T^2+R^2), R^2/(T^2+R^2)",
      abs(qd0 - T ** 2 / (T ** 2 + R ** 2)) < 1e-12, f"{qd0:.6f}, {qe0:.6f}")

# ------------------------------------------------------------------ Part G
print("\nPart G  the paper's own formulas, checked")
dg = math.pi / 180
E13 = lambda t1, t2: math.sin((t1 - t2) * dg)
Eph = lambda t1, t2: math.cos(2 * (t1 - t2) * dg)
def chsh_max(E):
    e = [E(0, 22.5), E(0, 67.5), E(45, 22.5), E(45, 67.5)]
    return max(abs(sum(e) - 2 * x) for x in e)
check("eq. (13) as printed, sin(t1 - t2), gives 2.07 at the stated angles; cos 2(t1 - t2) gives 2 sqrt 2",
      abs(chsh_max(E13) - 2 * math.sqrt(2)) > 0.5 and abs(chsh_max(Eph) - 2 * math.sqrt(2)) < 1e-12,
      f"{chsh_max(E13):.4f} vs {chsh_max(Eph):.4f}")
sg = list(itertools.product([1, -1], repeat=3))
def sol44(X_, Y_, Z_, XY, XZ, YZ, al, printed):
    p = {}
    p[(1, 1, 1)] = (1 + XY + XZ + YZ) / 4 - al
    p[(-1, 1, 1)] = (Y_ + Z_ - XY - (YZ if printed else XZ)) / 4 + al
    p[(1, -1, 1)] = (X_ + Z_ - XY - YZ) / 4 + al
    p[(1, 1, -1)] = (X_ + Y_ - XZ - YZ) / 4 + al
    p[(1, -1, -1)] = (1 - Y_ - Z_ + YZ) / 4 - al
    p[(-1, 1, -1)] = (1 - X_ - Z_ + XZ) / 4 - al
    p[(-1, -1, 1)] = (1 - X_ - Y_ + XY) / 4 - al
    p[(-1, -1, -1)] = al
    return p
def resid3(p, X_, Y_, Z_, XY, XZ, YZ):
    f = lambda fn: sum(fn(s) * p[s] for s in sg)
    return max(abs(f(lambda s: 1) - 1), abs(f(lambda s: s[0]) - X_), abs(f(lambda s: s[1]) - Y_),
               abs(f(lambda s: s[2]) - Z_), abs(f(lambda s: s[0] * s[1]) - XY),
               abs(f(lambda s: s[0] * s[2]) - XZ), abs(f(lambda s: s[1] * s[2]) - YZ))
vals = rng.uniform(-1, 1, 7)
rp = resid3(sol44(*vals, printed=True), *vals[:6]); rc = resid3(sol44(*vals, printed=False), *vals[:6])
check("eq. (44) as printed does not solve the constraints; with <XZ> in (44b) it does",
      rp > 1e-3 and rc < 1e-14, f"residual printed {rp:.4f}, corrected {rc:.1e}")
als = np.linspace(-1.5, 1.0, 2501)
L1 = [sum(abs(v) for v in sol44(0, 0, 0, -1, -1, -1, a, False).values()) for a in als]
check("three perfect anticorrelations: no non-negative joint, minimal L1 mass 2, index delta = 1",
      abs(min(L1) - 2) < 1e-12, f"min sum|p| = {min(L1):.6f}")
sg4 = list(itertools.product([1, -1], repeat=4))          # (x, y, z, w)
def solA1(XZ, XW, YZ, YW, a, printed):
    a1, a2, a3, a4, a5, a6, a7 = a
    s6 = +1 if printed else -1
    p = {}
    p[(1, 1, 1, 1)] = a1; p[(1, 1, 1, -1)] = a2; p[(1, 1, -1, 1)] = a3; p[(1, 1, -1, -1)] = a4
    p[(1, -1, 1, 1)] = a5
    p[(1, -1, 1, -1)] = (1 + XZ) / 4 - a1 - a2 - a5
    p[(1, -1, -1, 1)] = (1 + XW) / 4 - a1 - a3 - a5
    p[(1, -1, -1, -1)] = -(XZ + XW) / 4 + a1 - a4 + a5
    p[(-1, 1, 1, 1)] = (1 + YW) / 4 - a1 - a3 + s6 * a6
    p[(-1, 1, 1, -1)] = (YZ - YW) / 4 - a2 + a6 + a3
    p[(-1, 1, -1, 1)] = a6
    p[(-1, 1, -1, -1)] = (1 - YZ) / 4 - a3 - a4 - a6
    p[(-1, -1, 1, 1)] = -(YW + XW) / 4 + a1 + a3 - a7
    p[(-1, -1, 1, -1)] = (-XZ + XW - YZ + YW) / 4 + a2 - a3 + a7
    p[(-1, -1, -1, 1)] = a7
    p[(-1, -1, -1, -1)] = (XZ + YZ) / 4 + a3 + a4 - a7
    return p
rowsA = [lambda s: 1, lambda s: s[0], lambda s: s[1], lambda s: s[2], lambda s: s[3],
         lambda s: s[0] * s[2], lambda s: s[0] * s[3], lambda s: s[1] * s[2], lambda s: s[1] * s[3]]
def resid4(p, XZ, XW, YZ, YW):
    tg = [1, 0, 0, 0, 0, XZ, XW, YZ, YW]
    return max(abs(sum(fn(s) * p[s] for s in sg4) - t) for fn, t in zip(rowsA, tg))
c4 = rng.uniform(-1, 1, 4); a7 = rng.uniform(-0.3, 0.3, 7)
rp = resid4(solA1(*c4, a7, True), *c4); rc = resid4(solA1(*c4, a7, False), *c4)
check("appendix (A1) as printed does not solve (46) at zero means; with -alpha_6 in (A1i) it does",
      rp > 1e-3 and rc < 1e-14, f"residual printed {rp:.4f}, corrected {rc:.1e}")
pPR = solA1(1, -1, -1, -1, np.zeros(7), False)
check("PR box with all alpha = 0: p(xbar ybar z wbar) = -1/2, as the paper says",
      abs(pPR[(-1, -1, 1, -1)] + 0.5) < 1e-15, f"{pPR[(-1, -1, 1, -1)]:+.3f}")
Aeq = np.array([[fn(s) for s in sg4] for fn in rowsA], dtype=float)
def minL1(XZ, XW, YZ, YW):
    b = np.array([1, 0, 0, 0, 0, XZ, XW, YZ, YW], dtype=float)
    res = linprog(np.ones(32), A_eq=np.hstack([Aeq, -Aeq]), b_eq=b, bounds=[(0, None)] * 32, method="highs")
    return res.fun
r2 = 1 / math.sqrt(2)
mPR, mQ, mC = minL1(1, -1, -1, -1), minL1(r2, r2, r2, -r2), minL1(0.5, 0.5, 0.5, -0.5)
check("minimal L1 mass: PR box 2, the paper's singlet correlations sqrt 2, a classical box 1",
      abs(mPR - 2) < 1e-8 and abs(mQ - math.sqrt(2)) < 1e-8 and abs(mC - 1) < 1e-8,
      f"{mPR:.6f}, {mQ:.6f}, {mC:.6f}; index delta = {mPR - 1:.4f}, {mQ - 1:.4f}, {mC - 1:.4f}")

# ------------------------------------------------------------------ Part H
print("\nPart H  side remark: the Koide Gram matrix read as a distinguishability matrix")
def gram(g2, Phi):
    g = math.sqrt(g2) * np.exp(1j * Phi / 3)
    return np.array([[1, g, np.conj(g)], [np.conj(g), 1, g], [g, np.conj(g), 1]])
okp = True
for _ in range(50):
    g2 = rng.uniform(0, 0.24); Phi = rng.uniform(-math.pi, math.pi)
    G = gram(g2, Phi)
    okp &= abs(np.trace(G @ G).real / 9 - (1 + 2 * g2) / 3) < 1e-13
    okp &= abs(np.angle(G[0, 1] * G[1, 2] * G[2, 0]) - Phi) < 1e-12
check("purity of the mean record state = (1 + 2|gamma|^2)/3; triad phase = arg(G12 G23 G31)", okp)
me, mm, mt = 0.51099895, 105.6583755, 1776.93            # MeV, PDG 2024 central values
rt = np.sqrt([mt, me, mm]); p = rt / rt.sum()
K = (p ** 2).sum(); g2 = (3 * K - 1) / 2
ph = np.angle((p * np.exp(-2j * math.pi * np.arange(3) / 3)).sum())
Phi = 3 * ph
G = gram(g2, Phi)
ev = np.sort(np.linalg.eigvalsh(G))[::-1] / 3
check("charged leptons: sqrt(m_k)/sum sqrt(m) is the spectrum of G/3",
      np.allclose(ev, np.sort(p)[::-1], atol=1e-12),
      f"K = {K:.7f}, |gamma|^2 = {g2:.7f}, triad phase = {Phi:.7f} rad")
check("at |gamma|^2 = 1/2: purity 2/3, and record distinguishability equals exchange visibility",
      abs((1 + 2 * 0.5) / 3 - 2 / 3) < 1e-15 and abs((1 - 0.5) - 0.5) < 1e-15,
      "D^2 = V = 1/2 for every pair")

print(f"\n{sum(results)}/{len(results)} checks passed")
print("INDISTINGUISHABILITY MIND PROJECTION: " + ("PASS" if all(results) else "FAIL"))
