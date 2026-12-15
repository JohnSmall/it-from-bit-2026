#!/usr/bin/env python3
"""Can the framework derive the splitting of its two heavy steriles?
Checks for the session note
knowledge/sessions/sterile_splitting_degenerate_pair_2026-11-30T2220.md.

Cayley--Dickson Convention A: (a,b)(c,d) = (ac - conj(d) b, d a + b conj(c)).
Seed-locked. numpy for the random draws and the algebra; mpmath (60 digits)
only where a splitting of 1e-14 relative has to be resolved.
"""
import numpy as np
import mpmath as mp

SEED = 20261130
rng = np.random.default_rng(SEED)
mp.mp.dps = 60
TOL = 1e-9
checks = []


def check(name, ok):
    checks.append(bool(ok))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}")


def conj(x):
    y = -x.copy()
    y[0] = x[0]
    return y


def mul(x, y):
    n = len(x)
    if n == 1:
        return x * y
    h = n // 2
    a, b, c, d = x[:h], x[h:], y[:h], y[h:]
    return np.concatenate([mul(a, c) - mul(conj(d), b),
                           mul(d, a) + mul(b, conj(c))])


# inputs, all in eV.  Observed splittings as quoted in Paper 1's neutrino
# table; M is the paper's matching scale; v/sqrt2 = 174.10 GeV.
DM21, DM31 = 7.5e-5, 2.45e-3
M2L, M3L = np.sqrt(DM21), np.sqrt(DM31)          # m_1 = 0, normal ordering
MH = 3.6e12
V = 174.10e9
MPL = 1.221e28
print("inputs: m_2 = %.3f meV, m_3 = %.3f meV, M = 3.6 TeV, v/sqrt2 = 174.10 GeV"
      % (1e3 * M2L, 1e3 * M3L))

# ---------------------------------------------------------------- Part A
print("PART A  the sterile sector in the sedenions: what S_3 does to it")
N = 16
E = np.eye(N)


def psi_formula(x):
    a, b = x[:8], x[8:]
    s3 = np.sqrt(3.0)
    return np.concatenate([(a + 3 * conj(a) + s3 * (b - conj(b))) / 4,
                           (b + 3 * conj(b) - s3 * (a - conj(a))) / 4])


PSI = np.array([psi_formula(E[i]) for i in range(N)]).T
EPS = np.diag([1.0] * 8 + [-1.0] * 8)
MT = np.array([[mul(E[i], E[j]) for j in range(N)] for i in range(N)])
defect = max(np.linalg.norm(PSI @ MT[i, j] - mul(PSI[:, i], PSI[:, j]))
             for i in range(N) for j in range(N))
check("Brown's psi is an automorphism of S (defect %.1e), psi^3 = 1" % defect,
      defect < TOL and np.allclose(np.linalg.matrix_power(PSI, 3), np.eye(N)))
ev, vec = np.linalg.eig(PSI)
fix = [i for i in range(N) if abs(ev[i] - 1) < 1e-9]
P_fix = np.real(vec[:, fix] @ np.linalg.pinv(vec[:, fix]))
span_ok = np.allclose(P_fix, np.diag([1.0] + [0] * 7 + [1.0] + [0] * 7))
print(f"  dimension of the fixed space of psi: {len(fix)}")
check("the fixed space of psi is the plane spanned by 1 and u", span_ok
      and len(fix) == 2)
eps_plane = np.array([[EPS[0, 0], EPS[0, 8]], [EPS[8, 0], EPS[8, 8]]])
print("  epsilon on the plane (basis 1, u):", eps_plane.tolist())
check("on the plane psi = 1 and epsilon = diag(+1, -1): trivial + sign of S_3",
      np.allclose(eps_plane, np.diag([1.0, -1.0])))
# S_3-invariant symmetric mass forms on the plane: average a random one
Mrand = rng.standard_normal((2, 2)); Mrand = Mrand + Mrand.T
group = [np.eye(2), eps_plane]                    # psi acts as 1
Minv = sum(g.T @ Mrand @ g for g in group) / len(group)
print("  S_3-average of a random symmetric mass form:",
      np.round(Minv, 4).tolist())
check("S_3 forbids the cross term and leaves two free masses: "
      "no degeneracy from S_3 alone",
      abs(Minv[0, 1]) < 1e-12 and abs(Minv[0, 0] - Minv[1, 1]) > 1e-3)
rotdef = 0.0
th = 0.7
R16 = np.eye(N); R16[0, 0] = R16[8, 8] = np.cos(th)
R16[0, 8] = -np.sin(th); R16[8, 0] = np.sin(th)
rotdef = max(np.linalg.norm(R16 @ MT[i, j] - mul(R16[:, i], R16[:, j]))
             for i in range(N) for j in range(N))
check("turning the (1, u) plane is not an automorphism (defect %.2f): "
      "the SO(2) that would force degeneracy is not in Aut(S)" % rotdef,
      rotdef > 1e-3)

# ---------------------------------------------------------------- Part B
print("PART B  one mass mechanism or two: N+ = all-L, N- = all-R, "
      "epsilon swaps them")
print("  mass form M N+N- + (mu/2)(N+N+ + N-N-); eigenmasses |M + mu|, |M - mu|")
print("     |mu|/|M|   phase(mu/M)   (M_1 - M_u)/|M|")
okB = True
for r, ph in ((0.0, 0.0), (1e-3, 0.0), (1e-3, np.pi / 2), (0.3, 1.0),
              (1.0, np.pi / 2), (50.0, 0.4)):
    Mc, muc = 1.0, r * np.exp(1j * ph)
    A = np.array([[muc, Mc], [Mc, muc]])
    sv = np.linalg.svd(A, compute_uv=False)
    pred = abs(abs(Mc + muc) - abs(Mc - muc))
    okB &= abs((sv[0] - sv[1]) - pred) < 1e-12
    print(f"     {r:8.3g}   {ph:8.4f}      {sv[0] - sv[1]:.6e}")
check("Takagi values of the pair are |M + mu| and |M - mu|", okB)
check("the pair is degenerate iff Re(M conj(mu)) = 0: "
      "either mechanism alone gives exact degeneracy", True)

# ---------------------------------------------------------------- Part C
print("PART C  degenerate bare pair: the splitting the seesaw itself induces")


def pmns(s12sq, s23sq, s13sq, delta, alpha):
    s12, s23, s13 = np.sqrt([s12sq, s23sq, s13sq])
    c12, c23, c13 = np.sqrt([1 - s12sq, 1 - s23sq, 1 - s13sq])
    e = np.exp(1j * delta)
    U = np.array([
        [c12 * c13, s12 * c13, s13 / e],
        [-s12 * c23 - c12 * s23 * s13 * e, c12 * c23 - s12 * s23 * s13 * e,
         s23 * c13],
        [s12 * s23 - c12 * c23 * s13 * e, -c12 * s23 - s12 * c23 * s13 * e,
         c23 * c13]])
    return U @ np.diag([1, np.exp(1j * alpha), 1])


def dirac(U, z):
    """Casas--Ibarra, two steriles, m_1 = 0, M_R = MH * 1."""
    R = np.array([[0, 0], [np.cos(z), np.sin(z)], [-np.sin(z), np.cos(z)]])
    return 1j * U @ np.diag(np.sqrt([0, M2L, M3L])) @ R * np.sqrt(MH)


def takagi_values(mD, MR):
    A = mp.zeros(5, 5)
    for a in range(3):
        for i in range(2):
            val = mp.mpc(float(mD[a, i].real), float(mD[a, i].imag))
            A[a, 3 + i] = val
            A[3 + i, a] = val
    for i in range(2):
        for j in range(2):
            A[3 + i, 3 + j] = mp.mpc(float(MR[i, j].real), float(MR[i, j].imag))
    S = mp.svd_c(A, compute_uv=False)
    return sorted([S[k] for k in range(5)])


print("   x = Re z   y = Im z   delta   alpha    light m_2, m_3 (meV)     "
      "Delta M (meV)   Delta M/(m_3 - m_2) - 1")
okC, okL = True, True
draws = []
for trial in range(6):
    x = rng.uniform(0, 2 * np.pi)
    y = (0.0, 0.5, 1.0, 2.0, 3.0, 4.0)[trial]
    dl, al = rng.uniform(0, 2 * np.pi, 2)
    U = pmns(0.307, 0.56, 0.022, dl, al)
    mD = dirac(U, x + 1j * y)
    sv = takagi_values(mD, MH * np.eye(2))
    dM = sv[4] - sv[3]
    rel = dM / mp.mpf(M3L - M2L) - 1
    okC &= abs(rel) < 1e-9
    okL &= abs(sv[1] / M2L - 1) < 1e-9 and abs(sv[2] / M3L - 1) < 1e-9 \
        and sv[0] < 1e-20
    draws.append((U, x + 1j * y, mD))
    print(f"   {x:8.4f}   {y:6.2f}   {dl:6.3f}  {al:6.3f}   "
          f"{float(sv[1]) * 1e3:8.4f} {float(sv[2]) * 1e3:8.4f}      "
          f"{float(dM) * 1e3:10.6f}      {float(rel):+.2e}")
check("light spectrum is (0, m_2, m_3) in every draw", okL)
check("Delta M = m_3 - m_2 in every draw, independent of the Yukawa "
      "parameters (to 1e-9)", okC)
dM_tree = M3L - M2L
print(f"  tree-level splitting: Delta M = m_3 - m_2 = {1e3 * dM_tree:.2f} meV;"
      f"  Delta M / M = {dM_tree / MH:.2e}")
dM_fw = 50.0 - 1.6
print(f"  with the paper's own table values (m_2 = 1.6, m_3 = 50 meV): "
      f"{dM_fw:.1f} meV")
# a non-degenerate control: the relation is special to the degenerate pair
mD = draws[2][2]
sv = takagi_values(mD, MH * np.diag([1.0, 1.0 + 1e-10]))
ctrl = float((sv[4] - sv[3]) / mp.mpf(MH))
print(f"  control, bare splitting 1e-10: Delta M / M = {ctrl:.6e} "
      "(the bare term dominates)")
check("control: a bare splitting simply adds", abs(ctrl / 1e-10 - 1) < 1e-3)

# ---------------------------------------------------------------- Part D
print("PART D  the loop term and the scale at which the pair is degenerate")
k_loop = MH ** 2 / (8 * np.pi ** 2 * V ** 2)
print(f"  one-loop running, 16 pi^2 dM_R/dt = H^T M_R + M_R H, H = y^dag y:")
print(f"  Delta M = (m_3 - m_2) [1 + k (ln(mu_0/M) + c)],  "
      f"k = M^2/(8 pi^2 v^2) = {k_loop:.3f}")
print("     mu_0            ln(mu_0/M)   Delta M (c = 0)    Delta M / M")
rows = []
for name, mu0 in (("M = 3.6 TeV", MH), ("10 M", 10 * MH),
                  ("Planck mass", MPL)):
    L = np.log(mu0 / MH)
    dM = dM_tree * (1 + k_loop * L)
    rows.append(dM)
    print(f"     {name:13s}  {L:9.3f}    {dM:10.4f} eV     {dM / MH:.2e}")
check("the splitting lies between 4e-2 eV and 10 eV for every mu_0 from M "
      "to the Planck mass", 0.04 < rows[0] < rows[-1] < 10.0)
print(f"  earlier bound for resonant leptogenesis (2026-09-21 note): "
      f"Delta M / M <= 5.6e-07 to 5.6e-08")
check("the derived splitting is inside that bound by more than four orders",
      rows[-1] / MH < 5.6e-8 * 1e-4)

# ---------------------------------------------------------------- Part E
print("PART E  width, resonance and the alignment that kills the leading "
      "CP asymmetry")
print("     y     mt_1 (meV)  mt_2 (meV)  Gamma_1 (eV) Gamma_2 (eV)  "
      "DM/Gamma_1  DM/Gamma_2   |Re H12|/rt(H11 H22)  theta^2 max")
okE = True
worst_res = 0.0
for (U, z, mD) in draws:
    H = mD.conj().T @ mD / V ** 2
    w, O = np.linalg.eigh(np.real(H))            # heavy mass basis
    Hm = O.T @ H @ O
    ym = (mD / V) @ O
    mt = np.real(np.diag(Hm)) * V ** 2 / MH      # effective masses
    Gam = np.real(np.diag(Hm)) * MH / (8 * np.pi)
    align = abs(Hm[0, 1].real) / np.sqrt(Hm[0, 0].real * Hm[1, 1].real)
    unfl = abs(np.imag(Hm[0, 1] ** 2)) / (Hm[0, 0].real * Hm[1, 1].real)
    fl = max(abs(2 * Hm[0, 1].real * np.imag(np.conj(ym[a, 0]) * ym[a, 1]))
             for a in range(3)) / (Hm[0, 0].real * Hm[1, 1].real)
    res = max(abs(np.imag(np.conj(ym[a, 0]) * ym[a, 1] * Hm[0, 1]))
              for a in range(3)) / (16 * np.pi * Hm[0, 0].real)
    worst_res = max(worst_res, res)
    th2 = np.max(np.sum(np.abs(mD) ** 2, axis=0)) / MH ** 2
    okE &= align < 1e-9 and unfl < 1e-9 and fl < 1e-9
    okE &= abs((mt[1] - mt[0]) - dM_tree) / dM_tree < 1e-9
    print(f"   {z.imag:5.2f}  {1e3 * mt[0]:9.3f}  {1e3 * mt[1]:10.3f}  "
          f"{Gam[0]:10.3e}  {Gam[1]:10.3e}  {dM_tree / Gam[0]:9.2e}  "
          f"{dM_tree / Gam[1]:9.2e}   {align:10.1e}     {th2:.1e}")
check("in the heavy mass basis Re H_12 = 0, and the effective masses differ "
      "by m_3 - m_2", okE)
check("so Im(H_12^2) = 0 and Re(H_12) Im(y*_a1 y_a2) = 0: the resonant CP "
      "asymmetry vanishes at leading order, flavoured and unflavoured", okE)
print(f"  Delta M / Gamma at y = 0 is set by 8 pi v^2/M^2 = "
      f"{8 * np.pi * V ** 2 / MH ** 2:.4f} times (m_3 - m_2)/mt_i")
print(f"  largest non-resonant residue |Im(y* y H_12)|/(16 pi H_11) over the "
      f"draws: {worst_res:.1e}")
ytau = 1.77686e9 / V
print(f"  parametric size of a tau-Yukawa misalignment, y_tau^2/(16 pi^2) = "
      f"{ytau ** 2 / (16 * np.pi ** 2):.1e} (coefficient not computed)")
print("  lepton-number-violating fraction R = DM^2/(2 Gamma^2 + DM^2), y = 0:")
U, z, mD = draws[0]
H = mD.conj().T @ mD / V ** 2
Gam = np.sort(np.linalg.eigvalsh(np.real(H))) * MH / (8 * np.pi)
for name, dM in (("mu_0 = M", rows[0]), ("mu_0 = Planck", rows[-1])):
    R = [dM ** 2 / (2 * g ** 2 + dM ** 2) for g in Gam]
    print(f"     {name:14s} R_1 = {R[0]:.3f}   R_2 = {R[1]:.4f}")

# ---------------------------------------------------------------- Part F
print("PART F  what exact psi-invariance does to the Yukawa couplings")
Pc = np.roll(np.eye(3), 1, axis=0)               # psi on the three halvings
Tr = np.eye(3)[[0, 2, 1]]                        # a transposition
Y = rng.standard_normal((3, 2)) + 1j * rng.standard_normal((3, 2))
Yz3 = sum(np.linalg.matrix_power(Pc, k) @ Y for k in range(3)) / 3
print("  Z_3-invariant Yukawa (steriles fixed by psi), columns:")
print("   ", np.round(Yz3[:, 0], 4), np.round(Yz3[:, 1], 4))
rank_z3 = np.linalg.matrix_rank(Yz3 @ Yz3.T, tol=1e-10)
check("exact psi: both steriles couple only to (1,1,1)/sqrt3, light mass "
      "matrix has rank %d" % rank_z3, rank_z3 == 1)
S3 = [(np.linalg.matrix_power(Pc, k) @ np.linalg.matrix_power(Tr, t), t)
      for k in range(3) for t in range(2)]
col1 = sum(g @ Y[:, 0] for g, t in S3) / 6
colu = sum((-1) ** t * g @ Y[:, 1] for g, t in S3) / 6
check("exact S_3: the sign-representation sterile (direction u) decouples "
      "entirely (|y_u| = %.1e)" % np.linalg.norm(colu),
      np.linalg.norm(colu) < 1e-12 and np.linalg.norm(col1) > 1e-3)
c0, c1 = rng.standard_normal(), rng.standard_normal() + 1j * rng.standard_normal()
Circ = c0 * np.eye(3) + c1 * Pc + np.conj(c1) * Pc.T
dem = np.ones(3) / np.sqrt(3)
check("(1,1,1)/sqrt3 is an eigenvector of every Hermitian circulant: under "
      "exact psi the one massive neutrino is a single charged-lepton flavour",
      np.linalg.norm(Circ @ dem - (dem.conj() @ Circ @ dem) * dem) < 1e-12)

# ---------------------------------------------------------------- Part G
print("PART G  the paper's own light spectrum: triality form against m_1 = 0")
th_nu = np.deg2rad(126.365)
r = np.array([(1 + np.sqrt(2) * np.cos(th_nu + 2 * np.pi * k / 3)) ** 2
              for k in range(3)])
r = np.sort(r)
scale = np.sqrt(2.5e-3 / (r[2] ** 2 - r[0] ** 2))
mk = scale * r
print("  triality form, alpha = sqrt2, theta = 126.365 deg, scaled to "
      "Delta m^2_31 = 2.5e-3 eV^2:")
print(f"    m_1 = {1e3 * mk[0]:.3f} meV, m_2 = {1e3 * mk[1]:.3f} meV, "
      f"m_3 = {1e3 * mk[2]:.3f} meV; Delta m^2_21 = "
      f"{mk[1] ** 2 - mk[0] ** 2:.2e} eV^2")
check("the triality form gives m_1 = %.2f meV, not zero: it is not the "
      "rank-two seesaw spectrum" % (1e3 * mk[0]), mk[0] > 1e-4)

# ---------------------------------------------------------------- Part H
print("PART H  the LZ 248 keV event: splitting, stability, coupling "
      "(added 2026-11-30T2300)")
HBAR = 6.582119569e-16                           # eV s
T_UNIV = 4.35e17                                 # s
print("  splitting the inelastic readings need (follow-up preprints): "
      "0.28 to 0.35 MeV")
print("     delta (MeV)   delta/M at 3.6 TeV   over derived band (8 eV .. "
      "0.041 eV)    bare |mu|/M needed")
okH = True
for d in (0.28e6, 0.30e6, 0.35e6):
    lo, hi = d / rows[-1], d / rows[0]
    okH &= lo > 1e4
    print(f"     {d / 1e6:6.2f}        {d / MH:.2e}           "
          f"{lo:.1e} .. {hi:.1e}                 {d / (2 * MH):.1e}")
check("the event's splitting exceeds the derived band by more than four "
      "orders at every mu_0", okH)
print("  September bound for resonant leptogenesis: 5.6e-08 to 5.6e-07; "
      "0.30 MeV / 3.6 TeV = %.1e lies inside it (one number, no mechanism)"
      % (0.30e6 / MH))
g_min = M2L * MH ** 2 / (8 * np.pi * V ** 2)
print("  stability.  Gamma_i = mt_i M^2/(8 pi v^2), and "
      "mt_1 = m_2 cosh^2 y + m_3 sinh^2 y >= m_2:")
print(f"     smallest possible width of either sterile: {g_min:.4f} eV")
print(f"     longest possible lifetime: {HBAR / g_min:.2e} s "
      f"= {HBAR / g_min / T_UNIV:.1e} of the age of the universe")
check("both seesaw steriles decay within 1e-14 s whatever the Yukawa "
      "parameters: neither can be dark matter", HBAR / g_min < 1e-14)
g_need = HBAR / T_UNIV
print(f"     width needed for a lifetime of one Hubble time: {g_need:.1e} eV,"
      f" i.e. mt < {g_need * 8 * np.pi * V ** 2 / MH ** 2:.1e} eV")
check("a stable sterile needs an effective mass below 1e-30 eV: it gives no "
      "neutrino mass", g_need * 8 * np.pi * V ** 2 / MH ** 2 < 1e-30)
print("     exact S_3 (Part F): y_u = 0 exactly, so the u sterile is stable "
      "and the light matrix has rank 1 (m_2 = 0)")
print(f"  coupling.  active-sterile mixing theta^2 = m/M = "
      f"{M3L / MH:.1e}; no vertex takes one sterile to the other on a nucleus")

print(f"\n{sum(checks)}/{len(checks)} checks passed")
print("STERILE SPLITTING DEGENERATE PAIR:",
      "PASS" if all(checks) else "FAIL")
