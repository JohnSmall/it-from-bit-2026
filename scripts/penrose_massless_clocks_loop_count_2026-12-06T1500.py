#!/usr/bin/env python3
"""Penrose: no mass, no clocks, no rulers.  Checks for the session note
knowledge/sessions/penrose_massless_clocks_loop_count_2026-12-06T1500.md

Seed-locked, no hidden state.  numpy + mpmath (dps 40).  No octonion
arithmetic is used, so no Cayley-Dickson convention enters.
Units: hbar = c = 1 unless a part says otherwise.

A  massive propagator: the complex surprisal S = -ln W is linear in the
   interval, imaginary on the timelike side and real on the spacelike side,
   with slope m on both
B  massless propagator: S is logarithmic, a dilation shifts it by a constant,
   and the timelike side differs from the spacelike side by exactly i*pi
C  checkerboard (zigzag) paths: the mean number of chirality reversals is
   m*tau, the same at every velocity
D  radar: the ticks of a clock through A that are spacelike to B number
   tau1 + tau2 with tau1*tau2 = s^2, minimum 2s
E  mass as an exchange rate between counts; a set of null momenta has a
   rest frame iff they are not all parallel
F  numbers: Compton rates, the de Sitter record budget
"""
import math
import numpy as np
import mpmath as mp

SEED = 20261206
rng = np.random.default_rng(SEED)
mp.mp.dps = 40

results = []
def check(name, ok, detail=""):
    results.append(bool(ok))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))

print("PENROSE, MASSLESS CLOCKS AND THE LOOP COUNT")
print(f"seed {SEED}, mpmath dps {mp.mp.dps}")

# ---------------------------------------------------------------- Part A
print("\nPart A  massive scalar Wightman function, S = -ln W")
def W_space(m, s):
    """spacelike separation s > 0"""
    m, s = mp.mpf(m), mp.mpf(s)
    return m * mp.besselk(1, m * s) / (4 * mp.pi**2 * s)
def W_time(m, tau):
    """future timelike separation tau > 0 (t -> t - i eps)"""
    m, tau = mp.mpf(m), mp.mpf(tau)
    return 1j * m * mp.hankel2(1, m * tau) / (8 * mp.pi * tau)

m = mp.mpf(1)
print("   x = m*s or m*tau     d(Re S)/ds spacelike     d(Im S)/dtau timelike")
worst_s, worst_t = 0, 0
for x in (20, 50, 100, 200, 400):
    h = mp.mpf("0.001")
    dRe = (-mp.log(abs(W_space(m, x + h))) + mp.log(abs(W_space(m, x - h)))) / (2 * h)
    # phase is continuous over 2h, so take arg of the ratio
    dIm = -mp.arg(W_time(m, x + h) / W_time(m, x - h)) / (2 * h)
    print(f"   {x:6d}              {mp.nstr(dRe, 10):>14}            {mp.nstr(dIm, 10):>14}")
    if x >= 100:
        worst_s = max(worst_s, abs(dRe - m - mp.mpf(3) / (2 * x)))
        worst_t = max(worst_t, abs(dIm - m))
check("spacelike: Re S grows at rate m per unit length, plus (3/2)/s", worst_s < 1e-4,
      f"worst residual {mp.nstr(worst_s, 3)} for m s >= 100")
check("timelike: Im S grows at rate m per unit proper time", worst_t < 1e-4,
      f"worst residual {mp.nstr(worst_t, 3)} for m tau >= 100")
# the two are one function continued through the cone: K1(i z) = -(pi/2) H2_1(z)
z = mp.mpf("7.3")
cont = abs(mp.besselk(1, 1j * z) + (mp.pi / 2) * mp.hankel2(1, z))
check("one function across the cone: K_1(iz) = -(pi/2) H^(2)_1(z)", cont < mp.mpf(10)**-30,
      f"residual {mp.nstr(cont, 3)}")
# modulus on the timelike side carries no linear term
r1 = abs(W_time(m, 200)) / abs(W_time(m, 400)); pred = mp.mpf(2) ** mp.mpf("1.5")
check("timelike modulus falls as tau^(-3/2): no linear real cost", abs(r1 / pred - 1) < 2e-3,
      f"|W(200)|/|W(400)| = {mp.nstr(r1, 8)}, 2^1.5 = {mp.nstr(pred, 8)}")
ph = abs(mp.arg(W_space(m, 50)))
check("spacelike phase is zero: no imaginary cost", ph < mp.mpf(10)**-30)
print("   one nat of real surprisal per reduced Compton wavelength of spacelike")
print("   separation; one radian of phase per reduced Compton time of proper time.")
print(f"   one bit of spacelike surprisal = ln 2 = {math.log(2):.6f} reduced Compton wavelengths")

# ---------------------------------------------------------------- Part B
print("\nPart B  the massless limit")
s0 = mp.mpf("3.7")
lim_s = W_space(mp.mpf(10)**-12, s0) * 4 * mp.pi**2 * s0**2
lim_t = W_time(mp.mpf(10)**-12, s0) * 4 * mp.pi**2 * s0**2
check("m -> 0 spacelike: W -> +1/(4 pi^2 s^2)", abs(lim_s - 1) < mp.mpf(10)**-20,
      f"ratio {mp.nstr(lim_s, 12)}")
check("m -> 0 timelike:  W -> -1/(4 pi^2 tau^2)", abs(lim_t + 1) < mp.mpf(10)**-20,
      f"ratio {mp.nstr(mp.re(lim_t), 12)}")
def S0(s):  # massless spacelike surprisal
    return mp.log(4 * mp.pi**2 * mp.mpf(s)**2)
lam = mp.mpf("17.5")
shifts = [S0(lam * s) - S0(s) for s in (0.01, 1, 300, 1e9)]
spread = max(shifts) - min(shifts)
check("massless: a dilation by lambda shifts S by 2 ln(lambda) at every separation",
      spread < mp.mpf(10)**-30 and abs(shifts[0] - 2 * mp.log(lam)) < mp.mpf(10)**-30,
      f"shift {mp.nstr(shifts[0], 10)}")
mm = mp.mpf("0.3")
sh_m = [(-mp.log(W_space(mm, lam * s)) + mp.log(W_space(mm, s))) for s in (1, 30, 300)]
check("massive: the same dilation shifts S by an amount that depends on s",
      abs(sh_m[2] - sh_m[0]) > 100, "shifts " + ", ".join(mp.nstr(v, 6) for v in sh_m))
dphase = mp.arg(W_time(mp.mpf(10)**-12, s0)) - mp.arg(W_space(mp.mpf(10)**-12, s0))
check("massless: timelike and spacelike sides differ by a phase of exactly pi, at every interval",
      abs(abs(dphase) - mp.pi) < mp.mpf(10)**-12, f"|phase| = {mp.nstr(abs(dphase), 12)}")
print("   so a massless field records the cone (where S diverges and the sign flips)")
print("   and nothing else: no count on either side of it.")

# ---------------------------------------------------------------- Part C
print("\nPart C  checkerboard paths: reversals count proper time")
def counts(P, Q):
    """exact number of lattice light-speed paths with P right and Q left steps
    having R direction reversals, for every R.  Returns dict R -> count."""
    out = {}
    kmax = min(P, Q) + 1
    for k in range(0, kmax + 1):
        # even R = 2k: start and end the same way
        if k >= 1:
            c = math.comb(P - 1, k) * math.comb(Q - 1, k - 1) + \
                math.comb(Q - 1, k) * math.comb(P - 1, k - 1)
            if c: out[2 * k] = out.get(2 * k, 0) + c
            # odd R = 2k-1: start and end opposite ways
            c = 2 * math.comb(P - 1, k - 1) * math.comb(Q - 1, k - 1)
            if c: out[2 * k - 1] = out.get(2 * k - 1, 0) + c
    return out
def brute(P, Q):
    out = {}
    N = P + Q
    for mask in range(1 << N):
        if bin(mask).count("1") != P: continue
        bits = [(mask >> i) & 1 for i in range(N)]
        R = sum(1 for i in range(1, N) if bits[i] != bits[i - 1])
        out[R] = out.get(R, 0) + 1
    return out
okb = all(counts(P, Q) == brute(P, Q) for P, Q in ((5, 4), (6, 6), (3, 8), (7, 2)))
check("closed-form path counts agree with brute-force enumeration (four cases)", okb)

w = mp.mpf("0.00005")         # w = epsilon * m, the weight per reversal
print(f"   weight per reversal eps*m = {w};  m*tau = 2 eps m sqrt(P Q)")
print("   columns: mean R over all paths (real weights); mean R over paths that start")
print("   and end in opposite directions, and its continuum value m tau I1/I0 + 1;")
print("   the same paths summed with weight i per reversal, divided by 2iw J0(m tau)")
print("         P         Q   velocity  m*tau   mean R all   mean R odd   continuum    i-sum / 2iw J0")
cases = ((200000, 200000), (400000, 100000), (100000, 400000), (50000, 800000), (20000, 2000000))
means, odds, ratios = [], [], []
for P, Q in cases:
    kmax = 160
    num = den = numo = deno = mp.mpf(0); osc = mp.mpc(0)
    for k in range(1, kmax):
        ce = math.comb(P - 1, k) * math.comb(Q - 1, k - 1) + math.comb(Q - 1, k) * math.comb(P - 1, k - 1)
        co = 2 * math.comb(P - 1, k - 1) * math.comb(Q - 1, k - 1)
        te = mp.mpf(ce) * w ** (2 * k); to = mp.mpf(co) * w ** (2 * k - 1)
        num += 2 * k * te + (2 * k - 1) * to; den += te + to
        numo += (2 * k - 1) * to; deno += to
        osc += mp.mpf(co) * (1j * w) ** (2 * k - 1)
    zt = 2 * w * mp.sqrt(mp.mpf(P) * Q)
    meanR = num / den; meanO = numo / deno
    ref = zt * mp.besseli(1, zt) / mp.besseli(0, zt) + 1
    rat = osc / (2j * w * mp.besselj(0, zt))
    v = (P - Q) / (P + Q)
    means.append(meanR); odds.append(meanO - ref); ratios.append(rat)
    print(f"   {P:7d}   {Q:7d}   {v:+.4f}   {mp.nstr(zt, 6):>5}   {mp.nstr(meanR, 8):>10}   {mp.nstr(meanO, 8):>10}"
          f"   {mp.nstr(ref, 8):>10}    {mp.nstr(mp.re(rat), 8)}")
zt = mp.mpf(20)
check("mean number of reversals equals m*tau to within one reversal, at every velocity",
      all(abs(x - zt) < 1 for x in means),
      f"m tau = 20, means {mp.nstr(min(means), 7)} to {mp.nstr(max(means), 7)}")
check("the count is the same at v = 0 and v = 0.98: it depends on P*Q only",
      max(means) - min(means) < mp.mpf("0.02"), f"spread {mp.nstr(max(means) - min(means), 3)}")
check("odd-class mean matches the continuum value m tau I1(m tau)/I0(m tau) + 1",
      all(abs(d) < mp.mpf("0.01") for d in odds),
      f"worst difference {mp.nstr(max(abs(d) for d in odds), 3)}")
check("with weight i per reversal the sum is the Bessel function J0(m tau): the Dirac kernel",
      all(abs(r - 1) < mp.mpf("0.005") for r in ratios),
      f"worst |ratio - 1| = {mp.nstr(max(abs(r - 1) for r in ratios), 3)}, a lattice effect of order k^2/P")
z0 = mp.besseljzero(0, 1); z1 = mp.besseljzero(0, 2)
print(f"   zeros of J0 at m tau = {mp.nstr(z0, 7)}, {mp.nstr(z1, 7)}, ...: spacing tends to pi,")
print("   so the amplitude changes sign once per half Compton period of proper time.")
# massless limit of the count
w0 = mp.mpf(10) ** -12
c = counts(60, 60)
tot = sum(mp.mpf(n) * w0 ** R * R for R, n in c.items()) / sum(mp.mpf(n) * w0 ** R for R, n in c.items())
check("m -> 0: the mean number of reversals falls to 1, the least a lattice path between the endpoints can have",
      abs(tot - 1) < mp.mpf(10) ** -6, f"mean R = {mp.nstr(tot, 8)} on a 60 + 60 lattice")

# ---------------------------------------------------------------- Part D
print("\nPart D  radar: the ruler is a clock and two light rays")
def mink(a, b):
    return a[0] * b[0] - np.dot(a[1:], b[1:])
worst_prod, worst_min, n_draws = 0.0, 1e9, 2000
min_ratio = 1e9
for _ in range(n_draws):
    # B spacelike to A = origin
    xb = rng.normal(size=3); xb *= rng.uniform(0.5, 5.0) / np.linalg.norm(xb)
    tb = rng.uniform(-0.95, 0.95) * np.linalg.norm(xb)
    B = np.array([tb, *xb]); s = math.sqrt(-mink(B, B))
    # clock through A with random velocity
    vdir = rng.normal(size=3); vdir /= np.linalg.norm(vdir)
    beta = rng.uniform(0, 0.99); g = 1 / math.sqrt(1 - beta**2)
    u = np.array([g, *(g * beta * vdir)])
    # events tau*u on the clock null-connected to B: tau^2 - 2 tau (u.B) + B.B = 0
    ub = mink(u, B)
    disc = math.sqrt(ub**2 + s**2)
    tau_plus, tau_minus = ub + disc, ub - disc      # reception (>0), emission (<0)
    t1, t2 = -tau_minus, tau_plus
    worst_prod = max(worst_prod, abs(t1 * t2 - s**2) / s**2)
    min_ratio = min(min_ratio, (t1 + t2) / (2 * s))
check("tau1 * tau2 = s^2 for every clock through A", worst_prod < 1e-9,
      f"{n_draws} draws, worst relative residual {worst_prod:.2e}")
check("the stretch of the clock spacelike to B lasts tau1 + tau2 >= 2s", min_ratio >= 1 - 1e-12,
      f"minimum (tau1+tau2)/2s over draws = {min_ratio:.6f}")
# equality case
B = np.array([0.0, 3.0, 0.0, 0.0]); u = np.array([1.0, 0, 0, 0])
ub = mink(u, B); disc = math.sqrt(ub**2 + 9.0)
check("equality when the clock is at rest in the frame where A and B are simultaneous",
      abs((ub + disc) - (-(ub - disc))) < 1e-15 and abs(2 * disc - 6.0) < 1e-15)
print("   count of a clock's ticks that B can neither cause nor be caused by,")
print("   minimised over clocks through A:  N = 2 s / lambda_C  (lambda_C = h/mc).")

# ---------------------------------------------------------------- Part E
print("\nPart E  counts, ratios, and when null things have a rest frame")
# two clocks on one worldline: ratio of tick counts is the mass ratio, any worldline
me, mmu = 0.51099895, 105.6583755      # MeV, PDG values as in the ledger's Koide entry
worst = 0.0
for _ in range(200):
    # a random piecewise-inertial worldline: proper time is common to both clocks
    taus = rng.uniform(0.1, 2.0, size=5)
    T = taus.sum()
    N_e, N_mu = me * T, mmu * T
    worst = max(worst, abs(N_mu / N_e - mmu / me))
check("two species carried along one worldline: N_mu / N_e = m_mu / m_e, whatever the path",
      worst < 1e-9, f"ratio {mmu / me:.6f}")
# invariant mass of null momenta
def inv_mass2(ps):
    tot = ps.sum(axis=0); return mink(tot, tot)
ok_par, ok_non = True, True
for _ in range(500):
    n = rng.normal(size=3); n /= np.linalg.norm(n)
    Es = rng.uniform(0.1, 5, size=4)
    par = np.array([[E, *(E * n)] for E in Es])
    ok_par &= abs(inv_mass2(par)) < 1e-9
    dirs = rng.normal(size=(4, 3)); dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    non = np.array([[E, *(E * d)] for E, d in zip(Es, dirs)])
    ok_non &= inv_mass2(non) > 1e-6
check("null momenta all parallel: invariant mass zero, no rest frame", ok_par)
check("null momenta not all parallel: invariant mass positive, a rest frame exists", ok_non)
# a null zigzag between two walls a distance L apart, seen from a boosted frame
L = 1.0
worst = 0.0
for beta in (0.0, 0.3, 0.6, 0.9, 0.99):
    g = 1 / math.sqrt(1 - beta**2)
    # one round trip: rest-frame events (0,0) -> (L, L) -> (2L, 0); boost along x
    def boost(t, x): return (g * (t + beta * x), g * (x + beta * t))
    t0, x0 = boost(0, 0); t2, x2 = boost(2 * L, 0)
    tau = math.sqrt((t2 - t0) ** 2 - (x2 - x0) ** 2)
    worst = max(worst, abs(tau - 2 * L))
check("a null zigzag of width L returns after proper time 2L in every frame: a timelike helix",
      worst < 1e-12, "five boosts up to 0.99")

# ---------------------------------------------------------------- Part F
print("\nPart F  numbers")
h = 6.62607015e-34; hbar = h / (2 * math.pi); c = 299792458.0; kB = 1.380649e-23
G = 6.67430e-11; eV = 1.602176634e-19
def compton_hz(m_eV): return m_eV * eV / h
rows = (("electron", 0.51099895e6), ("proton", 938.27208816e6),
        ("nu_2 (8.66 meV, Paper 1)", 8.66e-3), ("nu_3 (49.5 meV, Paper 1)", 49.5e-3))
print("   species                       Compton frequency (Hz)   Compton wavelength (m)")
for name, mev in rows:
    print(f"   {name:28s}  {compton_hz(mev):.4e}               {c / compton_hz(mev):.4e}")
check("electron Compton frequency is 1.2356e20 Hz", abs(compton_hz(0.51099895e6) / 1.2356e20 - 1) < 1e-4)
H0 = 67.4 * 1e3 / 3.0856775814913673e22; OL = 0.685
HL = H0 * math.sqrt(OL); RH = c / HL
lP2 = hbar * G / c**3
S_dS = math.pi * RH**2 / lP2                    # in units of k_B
T_dS = hbar * HL / (2 * math.pi * kB)
print(f"   de Sitter radius c/H_Lambda          {RH:.3e} m   (H0 = 67.4, Omega_Lambda = 0.685)")
print(f"   de Sitter entropy  pi R^2 / l_P^2    {S_dS:.3e} k_B  =  {S_dS / math.log(2):.3e} bits")
print(f"   de Sitter temperature                {T_dS:.3e} K   k_B T = {kB * T_dS / eV:.3e} eV")
print(f"   k_B T_dS / m_e c^2                   {kB * T_dS / eV / 0.51099895e6:.3e}")
print(f"   k_B T_dS / m_nu2 c^2                 {kB * T_dS / eV / 8.66e-3:.3e}")
t_H = 1 / H0
print(f"   electron ticks in one Hubble time    {compton_hz(0.51099895e6) * t_H:.3e}")
check("de Sitter entropy is of order 1e122 k_B", 1e122 < S_dS < 1e123)
check("the horizon bath is colder than every massive species the framework has",
      kB * T_dS / eV < 1e-20 * 8.66e-3)

print(f"\n{sum(results)}/{len(results)} checks passed")
print("PENROSE MASSLESS CLOCKS LOOP COUNT: " + ("PASS" if all(results) else "FAIL"))
