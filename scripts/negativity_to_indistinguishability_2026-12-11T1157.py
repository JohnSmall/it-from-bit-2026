#!/usr/bin/env python3
"""Does negativity imply indistinguishability?  Checks for the proposed open
problem op:negativity-indistinguishability (session note
indistinguishability_mind_projection_2026-12-11T0715.md, section 16).

Seed-locked; numpy only; no hidden state.
"""
import numpy as np

SEED = 20261211
rng = np.random.default_rng(SEED)
np.set_printoptions(precision=6, suppress=True)

I2 = np.eye(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]], dtype=complex)
PAULI = [X, Y, Z]
SWAP = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]],
                dtype=complex)

passed = 0
total = 0


def check(ok, text, detail=""):
    global passed, total
    total += 1
    passed += bool(ok)
    print(f"  [{'PASS' if ok else 'FAIL'}] {text}" + (f"  ({detail})" if detail else ""))


def chsh_max(rho):
    """Horodecki 1995: max CHSH = 2 sqrt(sum of two largest eigenvalues of T^T T)."""
    T = np.array([[np.trace(rho @ np.kron(a, b)).real for b in PAULI] for a in PAULI])
    ev = np.sort(np.linalg.eigvalsh(T.T @ T))
    return 2 * np.sqrt(ev[-1] + ev[-2])


def marginals(rho):
    r = rho.reshape(2, 2, 2, 2)
    return np.einsum('ikjk->ij', r), np.einsum('kikj->ij', r)


print("PART A. The spin sector of a singlet holds no record of the particle label")
s = np.array([0, 1, -1, 0], dtype=complex) / np.sqrt(2)
rho_s = np.outer(s, s.conj())
f = (s.conj() @ SWAP @ s).real
print(f"  <singlet|SWAP|singlet> = {f:+.6f}")
check(abs(f + 1) < 1e-12, "singlet is a swap eigenstate on the spin sector", "fidelity of relabelling -1")
check(abs(chsh_max(rho_s) - 2 * np.sqrt(2)) < 1e-12, "singlet reaches the Tsirelson bound", f"{chsh_max(rho_s):.6f}")
# a species register that records the label fully does not touch either number
check(np.allclose(SWAP @ rho_s @ SWAP, rho_s), "spin state is exchange-invariant whatever the species register holds")

print("PART B. Exchange symmetry on the measured sector is vacuous for pure states")
a = rng.normal(size=2) + 1j * rng.normal(size=2); a /= np.linalg.norm(a)
b = rng.normal(size=2) + 1j * rng.normal(size=2); b /= np.linalg.norm(b)
prod = np.kron(a, b)
# identification V: a -> b, a_perp -> b_perp ; swap_V = (V^dag x V) SWAP
ap = np.array([-a[1].conj(), a[0].conj()]); bp = np.array([-b[1].conj(), b[0].conj()])
V = np.outer(b, a.conj()) + np.outer(bp, ap.conj())
swapV = np.kron(V.conj().T, V) @ SWAP
fV = prod.conj() @ swapV @ prod
print(f"  random product state: <SWAP_V> = {fV.real:+.6f}{fV.imag:+.6f}i, CHSH max = {chsh_max(np.outer(prod, prod.conj())):.6f}")
check(abs(fV - 1) < 1e-12, "a product state is symmetric under a swap built from its own Schmidt bases")
check(chsh_max(np.outer(prod, prod.conj())) <= 2 + 1e-12, "and it has no CHSH violation", "symmetry without negativity")

print("PART C. Negativity without exchange symmetry on the measured sector")
phi = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
noise = np.kron(np.diag([1.0, 0.0]), I2 / 2)
print("     p     CHSH max   spec(rho_A)            spec(rho_B)")
rows = []
for p in (0.60, 0.70, 1 / np.sqrt(2), 0.75, 0.90):
    rho = p * np.outer(phi, phi.conj()) + (1 - p) * noise
    rA, rB = marginals(rho)
    sA, sB = np.sort(np.linalg.eigvalsh(rA)), np.sort(np.linalg.eigvalsh(rB))
    c = chsh_max(rho)
    rows.append((p, c, sA, sB))
    print(f"  {p:.4f}   {c:.6f}   [{sA[0]:.4f}, {sA[1]:.4f}]       [{sB[0]:.4f}, {sB[1]:.4f}]")
check(all(abs(c - 2 * np.sqrt(2) * p) < 1e-12 for p, c, _, _ in rows), "CHSH max = 2 sqrt2 p", "violated for p > 1/sqrt2")
p, c, sA, sB = rows[-1]
check(c > 2 and abs(sA[0] - sB[0]) > 0.04, "at p = 0.9 CHSH is violated and the marginal spectra differ",
      f"CHSH {c:.4f}; spectra differ by {abs(sA[0]-sB[0]):.4f}")
print("  unequal spectra: no unitary identification V makes the state swap_V-invariant,")
print("  so spin measurements alone tell the two particles apart, and CHSH is still violated")

print("PART D. The version that survives: negativity of 'which particle' needs an incomplete record")


def q_swapped(T, g2, chi=+1):
    R = 1 - T
    return (R * R - chi * g2 * T * R) / (T * T + R * R - 2 * chi * g2 * T * R)


print("   |gamma|^2   inf over T of q(swapped), bosons    attained near T")
Ts = np.linspace(0.501, 0.999, 4981)
infs = []
for g2 in (0.0, 0.1, 0.3, 0.5, 0.8, 0.95):
    q = q_swapped(Ts, g2)
    k = int(np.argmin(q))
    infs.append(q[k])
    print(f"     {g2:.2f}        {q[k]:+.6f}                         {Ts[k]:.3f}")
check(infs[0] >= 0, "full record (gamma = 0): no boundary condition gives a negative value")
check(all(x < 0 for x in infs[1:]), "any incomplete record (gamma != 0): some boundary condition gives a negative value")
check(all(infs[i + 1] < infs[i] for i in range(len(infs) - 1)), "the worst-case negativity is monotone in |gamma|^2")
check(all(q_swapped(Ts, g2, chi=-1).min() >= 0 for g2 in (0.0, 0.5, 1.0)),
      "fermions: no negativity at any record overlap", "the sign of the exchange matters to the converse")
g2 = 0.3
Tthr = 1 / (1 + g2)
check(abs(q_swapped(Tthr, g2)) < 1e-12, "threshold |gamma|^2 = R/T reproduced", f"gamma^2 = 0.3, T = {Tthr:.6f}")

print()
print(f"{passed}/{total} checks passed")
print("NEGATIVITY TO INDISTINGUISHABILITY: " + ("PASS" if passed == total else "FAIL"))
