# Kaluza--Klein in fifteen dimensions, and the three generations

Session note, 2026-11-30T0120, Fable 5.2 with JS (maintainer). Status: **parked**. JS's ruling,
2026-11-30: too speculative for Paper 1; an interesting line of investigation; keep it in the
internal documentation so the line of thinking is not lost, and no more than that. The proposals
in section 9 are therefore not to be entered in the ledgers and the bib batch is not to be
imported until JS reopens the thread. Nothing in paper1/ or paper2/ was changed. No ledger entries written; proposals are in
section 9. Continues `kaluza_klein_size_vs_algebra_2026-10-30T1200.md` (parked), which asked what
replaces the Kaluza--Klein (KK) radius.

JS's prompt, in short. The spacetime section says the directions beyond three cannot join a
large-scale metric because the octonions are not associative, which is a close analogue of rolled-up
dimensions. If spacelike distance counts non-computable loops there are infinitely many loops to
account for. The sedenions give three generations and nothing new appears beyond them, only
compositions. So: extend Kaluza--Klein to fifteen dimensions to get three generations?

Read for this note: `paper1/spacetime_from_non-computability.tex` (`sec:comp-distance`,
`sec:three-dimensions`, the paragraph "The S^7 sector as internal structure"),
`paper1/sedenions_generations_section_2026-08-27.tex` (all), `sec:wf-chain-type` in the Wigner's
friend section, `knowledge/invalid_routes.md` (2026-09-11 and 2026-09-12 sedenion entries), and
the October KK note.

## 0. Verdict

As Kaluza--Klein proper, with fifteen real extra dimensions: no. Section 2 gives four reasons, and
the paper's own diagnosis ("algebraic rather than geometric") already forbids it.

As the framework's own analogue, a ladder of loop families ordered by how well their relays
compose: yes, and the fourth rung of that ladder is the generation label. Most of this is what
`sec:sedenions-generations` and `sec:wf-chain-type` already say. Four things are new, all checked
by the script in section 8:

1. The ladder has a clean fourth step. At the sedenions even two relays fail to compose; only a
   single link composes with itself. That is a second reason for "flavour, not force", independent
   of the component-group argument (section 3).
2. The fifteen directions split as 15 = 7 x 2 + 1. The generation label lives in one two-plane,
   whose only surviving symmetry is the triangle group; the automorphism defect of a rotation by
   theta in that plane is exactly |exp(3 i theta) - 1| (section 4).
3. The fifteen-sphere is already in the paper. The unit sedenions and the three-qubit state sphere
   are the same S^15 in the same R^16, with two multiplications. Brown's psi acts on the register
   C^8 as diag(1, w, ..., w), w = exp(-2 pi i/3); it lies outside Spin(9) and commutes there only
   with g2 + u(1), so it cannot be blind to the weak SU(2) without the fourth wire (section 5).
4. The infinity of loops is answered by Adams's vector-field theorem and Bott periodicity, and the
   period is sixteen (section 6).

## 1. What "fifteen dimensions" can mean

Im S is fifteen-dimensional as Im O is seven-dimensional, and the unit sedenions are S^15. Two
countings are possible and the note keeps them apart. Nested: C in H in O in S, so the fifteen
contain the seven, which contain the three, which contain the one. Added: the fibres S^1, S^3,
S^7 of the three Hopf fibrations are separate spheres, 1 + 3 + 7 = 11, and with S^15,
1 + 3 + 7 + 15 = 26. The second counting is taken up in section 7 as a rhyme and nothing more.

## 2. Literal Kaluza--Klein in fifteen dimensions fails four ways

(a) Chirality. In KK the families are zero modes of the internal Dirac operator, counted by an
index. A total dimension of 4 + 15 = 19 is odd, and there are no Weyl spinors in odd dimensions;
4 + 7 = 11 has the same defect, which is why the seven-sphere compactification of eleven-dimensional
supergravity is non-chiral. More generally a compact internal space with a continuous isometry
group gives no chiral fermions from the metric alone (Witten 1983, resting on Atiyah--Hirzebruch
1970; both VERIFY-CITE, cited from memory). The framework's fermions are chiral.

(b) A discrete symmetry permutes families; it does not count them. In KK and string
compactification a discrete isometry of the internal space becomes a discrete gauge symmetry in
four dimensions (Krauss--Wilczek 1989) and acts as a family symmetry on whatever number of
families the index supplies (Kobayashi et al. 2007 for the string-orbifold case, where S_3 and
larger groups arise from permuting fixed points). The number three there comes from topology, the
three fixed points of a Z_3 rotation on a two-torus (Dixon--Harvey--Vafa--Witten 1985), not from
the order of the symmetry acting on a sphere.

(c) The symmetric ansatz is unavailable. KK needs the internal space to be homogeneous under the
group that becomes the gauge group. G_2 is transitive on S^6 = G_2/SU(3), which is where colour
comes from. Aut(S) = G_2 x S_3 has dimension 14 and its generic orbit on the unit sphere S^14 of
Im S has dimension 11 (Part E). The isometry groups that are transitive on S^15 are SO(16) and
its subgroups down to Spin(9) (Ziller 1982 for the homogeneous Einstein metrics), and those give
120 or 36 gauge bosons and no S_3.

(d) Size. Fifteen real dimensions bring fifteen-odd moduli, a tower at n/R and a radion. The
October note recorded that the framework has denied itself a size and gains "no tower, no radion"
from it. Three generations are not a tower: the masses are not in integer ratios and the tower
would not stop at three.

Proposed as an invalid route in section 9.

## 3. The framework's analogue: a ladder of composability

The paper's replacement for a rolled-up dimension is a family of antitelephone loops whose relays
fail to compose (`sec:comp-distance`). Part A extends the test one rung:

| rung | what relays do | what is lost | what the family is |
|---|---|---|---|
| C | compose in any order | nothing | a count: time, phase |
| H | compose in any bracketing | order | a ruler: three directions of space |
| O | compose in pairs; three compose only inside one H | bracketing | a filter: colour |
| S | do not compose in pairs; one link composes with itself | pairwise composition, and the norm | a label |
| T and above | as S | nothing further | copies |

At the sedenions the alternator (x, x, y) is non-zero, |xy| differs from |x||y| by up to 0.33 on
unit elements, and two generic sedenions generate the whole algebra (dimension 16), where two
octonions generate a quaternion subalgebra (dimension 4). So there is no two-link relay: a relay
from A to C through B is not a transport at all, because the product does not preserve the size of
what is carried and lies in no associative subalgebra. Flexibility and power-associativity
survive, at S and at T, and nothing further is lost at any later rung (standard; Baez 2002,
section 2.2).

Reading (CANDIDATE if JS wants it; it is a reading, not a derivation). A force is an exchange,
and an exchange is a two-link composite. A family of loops in which two links do not compose
exchanges nothing, so it carries no boson. That is "flavour, not force" from the composition law,
beside the paper's argument from the component group. What does survive at every rung is the
single link with itself: one generic element generates a copy of C (Part A, "gen1" = 2 at every
rung). A copy of C is a phase clock. The generations differ in nothing that is exchanged and only
in mass and mixing, and mass is the clock rate. This is the right shape; it derives no number.

Caution. The generations are not three sedenion directions. They are the psi-orbit of the
octonion subalgebra, per the paper and the 2026-09-12 entry of invalid_routes.md. The ladder says
why the fourth rung can only label; the count of three is still Brown's theorem.

## 4. The fifteen split as 7 x 2 + 1, and the label lives in one plane

Im S = Im O + R u + (Im O) u. Part B verifies that Brown's psi is the identity on span(1, u) and
a rotation by -120 degrees in each of the seven planes (e_k, e_k u), and that epsilon reflects
them. So

    S = (R + Im O) x R^2,   psi = 1 on R x R^2,   psi = 1 x R(-120 deg) on Im O x R^2,

and the whole of S_3 acts on the single R^2 factor as the symmetries of a triangle, with G_2
acting on the Im O factor and commuting. The "extra dimensions" of the generation label are
therefore two, not fifteen: one plane, tensored with the seven octonionic directions, plus the
fixed line of u that the paper reads as the sterile sector (candidate).

New fact (Part B). A rotation by theta in the seven planes is an automorphism only at multiples
of 120 degrees, and its automorphism defect, maximised over basis products, is exactly

    defect(theta) = |2 sin(3 theta / 2)| = |exp(3 i theta) - 1|

(ratio 1.0000 at every angle tested). The plane's U(1) is broken to Z_3 by a cubic, and the only
invariant of a direction in the plane is three times its angle. The Koide form's Z_3-invariant
phase is 3 delta (ledger, 2026-09-11). This says where a cubic invariant lives. It does not
supply delta: the generation frame as a source of 2/9 is a closed route (invalid_routes.md,
2026-09-12) and is not retried here.

The KK-side precedent is real and worth one citation if this ever reaches the paper: the Z_3
orbifold, a rotation by a third of a turn in complex planes of the internal space, is the classic
three-generation compactification, and its family symmetry contains S_3 (Dixon et al. 1985;
Kobayashi et al. 2007). The difference is the one the paper already draws: there the plane is a
torus with a size and the three are fixed points; here the plane has no size and the three are
images of a subalgebra.

## 5. The fifteen-sphere is already in the paper

The three-qubit state space is the unit sphere of C^8 = O^2 = R^16, the total space of the last
Hopf fibration S^15 -> S^8, with symmetry Spin(9), in which the paper finds G_SM (`prop:gsm`).
The real sedenions are O + O u = R^16: the same sphere with a different multiplication. Nothing
has to be added to obtain "fifteen dimensions". Parts C and D make the comparison exact.

- Right multiplication by u squares to -1 and is the complex unit: R_u(a + bu) = -b + au. It
  lies in spin(9) (it is Gamma_0 Gamma_1), so it is the register's own i.
- In the coordinates z_0 = (1-component), z_k = a_k + i b_k, psi is complex-linear and equals
  diag(1, w, w, w, w, w, w, w), w = exp(-2 pi i/3). Up to a global phase it is a phase of 2 pi/3
  on the single component along the octonion identity. Epsilon is antilinear: it is complex
  conjugation. The three doubling involutions are three complex conjugations, and the three
  halvings O, psi O, psi^2 O are three real forms of C^8, R + w^k R^7, meeting in the real line.
- psi does not preserve the Spin(9) structure (it carries the nine gamma matrices out of their
  span, residual 3.1). Its commutant in spin(9) has dimension 15 and is g2 + u(1), the u(1)
  being R_u. That algebra has rank 3 and G_SM has rank 4.

Consequence. On the real sedenions, read on the three-qubit register, the generation symmetry
commutes with colour and with one U(1) but cannot commute with all of SU(3) x SU(2) x U(1). The
weak SU(2) sees it. This is the precise reason the fourth wire is needed and is consistent with
the paper's "the symmetry that moves it is not present one rung down" and with Gresnigt's passage
from Cl(8) to Cl(10) for the weak sector. It also sharpens a sentence the paper should not
overstate: G_2-commuting is not G_SM-commuting; the latter needs C x S, the complexified
sedenions, where i and u are different units.

Possible lead for `op:generation-mechanism` (the shadow theorem), offered as CONJECTURE: the
projection from four wires to three that the open problem asks for may be the identification of
u with i, under which psi becomes the relative phase diag(1, w, ..., w) on the register and the
three halvings become three real forms. Whether the K_3 frustration classes are the images of
those real forms is not checked.

## 6. The infinity of loops

JS's worry: distance counts non-computable loops, and there are infinitely many. Two theorems
bound what the infinitely many can do.

Adams 1962: the sphere S^(N-1) carries exactly rho(N) - 1 everywhere-independent tangent fields,
rho the Radon--Hurwitz number. Part F:

| rung | sphere | dimension | consistent fields |
|---|---|---|---|
| 1 | S^1 | 1 | 1 |
| 2 | S^3 | 3 | 3 |
| 3 | S^7 | 7 | 7 |
| 4 | S^15 | 15 | 8 |
| 5 | S^31 | 31 | 9 |
| 6 | S^63 | 63 | 11 |
| 7 | S^127 | 127 | 15 |
| 8 | S^255 | 255 | 16 |

The paper's first test in `sec:three-dimensions` is consistent transport round a loop, which it
takes as parallelisability. That test already removes every sphere above S^7 before associativity
is asked, so the infinite tail never reaches the distance count. The quantitative form adds two
things. The consistent directions grow like twice the logarithm of the dimension, so the
consistent fraction goes to zero. And the eight fields on S^15 are Gamma_0 Gamma_k of the Spin(9)
structure (Part D): everything consistent on the fifteen-sphere is octonionic, and the sedenion
product contributes no consistent transport at all.

Bott periodicity, in the Clifford form of Atiyah--Bott--Shapiro 1964: Cl_(k+8) = Cl_k x R(16),
whence rho(16 m) = rho(m) + 8 (checked for m < 200). Every structure of consistent transports
past sixteen dimensions is an earlier one tensored with the 16 x 16 real matrices. That is a
theorem behind "no new structures, only compositions", and its unit is the sedenions' dimension.

Caution, to be stated wherever this is used. The paper's "copies thereafter" is a statement
about the Cayley--Dickson tower, Aut(A_n) = Aut(A_(n-1)) x S_3 (Brown; Eakin--Sathaye). Bott's
is about the Clifford tower. The two towers agree up to the quaternions and part company at the
octonions. Both stabilise at sixteen real dimensions; no theorem known to me connects the two
stabilisations. RHYME until one does.

So the answer to the worry: the infinitely many loops are infinitely many copies, which is to
say many systems, and not infinitely many kinds of direction. The kinds are four: a count, a
ruler, a filter, a label.

## 7. Two rhymes, fenced

- 1 + 3 + 7 = 11 and 1 + 3 + 7 + 15 = 26. Eleven is the dimension in which Witten 1981 showed
  seven extra dimensions to be the minimum for SU(3) x SU(2) x U(1), and in which the
  parallelised seven-sphere with octonionic torsion is a solution (Englert 1982; Duff--Nilsson--
  Pope 1986). Twenty-six is the bosonic string's. The first has some structure behind it, since
  the octonions are what parallelise S^7. The second has none that I can state. Note also that
  the minimal seven-dimensional spaces with the Standard Model's symmetry are not S^7, whose
  SO(8) does not contain SU(3) x SU(2) x U(1), but quotients built on CP^2 x S^2 x S^1; Spin(9)
  on S^15 does contain it. JS flags numerology; this is recorded so that it is not rediscovered
  and built on.
- The Z_3 orbifold (section 4).

## 8. Script and exact stdout

`scripts/kaluza_klein_fifteen_sedenion_2026-11-30T0120.py`, seed 20261130, Convention A, pure
numpy. Exact stdout:

```
PART A  the composition ladder, rungs 1..5 (200 random unit triples)
  rung dim  commut   assoc    altern   flexible power    |xy|-1   gen1 gen2 gen3
  C     2   0.0e+00  2.5e-16  2.5e-16  0.0e+00  2.5e-16  3.3e-16     2    2    2
  H     4   2.0e+00  3.3e-16  2.7e-16  3.6e-16  3.4e-16  3.3e-16     2    4    4
  O     8   2.0e+00  1.8e+00  4.6e-16  3.1e-16  3.6e-16  3.3e-16     2    4    8
  S    16   2.4e+00  2.1e+00  8.8e-01  4.6e-16  4.7e-16  3.3e-01     2   16   16
  T    32   2.4e+00  2.4e+00  1.1e+00  3.5e-16  4.0e-16  2.4e-01     2   32   32
  [PASS] C: commutative, associative
  [PASS] H: not commutative, associative
  [PASS] O: not associative, alternative, norm multiplicative
  [PASS] S: not alternative, norm not multiplicative, flexible, power-assoc.
  [PASS] T: loses nothing further (flexible, power-associative)
  [PASS] one generic element generates a copy of C at every rung
  [PASS] two generic octonions generate H (dim 4)
  two generic sedenions generate a subalgebra of dimension 16; two generic trigintaduonions, 32
PART B  Brown's psi on S = O + O u, and the plane it turns
  [PASS] psi is an automorphism of S (defect 1.1e-16)
  [PASS] psi^3 = 1
  [PASS] psi = rotation by -120 deg in the seven planes (e_k, e_k u), identity on (1, u)
  [PASS] epsilon is an automorphism and eps psi eps = psi^-1
  automorphism defect of the rotation by theta in the seven planes:
   theta/deg   defect     defect / |2 sin(3 theta/2)|
         0    0.00e+00        nan
        30    1.41e+00     1.0000
        45    1.85e+00     1.0000
        60    2.00e+00     1.0000
        90    1.41e+00     1.0000
       120    6.47e-16        nan
       150    1.41e+00     1.0000
       180    2.00e+00     1.0000
       240    1.54e-15        nan
       300    2.00e+00     1.0000
  [PASS] the rotation is an automorphism only at multiples of 120 deg
  [PASS] turning the (1, u) plane as well is never an automorphism at 120 deg
PART C  S as C^8: the complex unit is right multiplication by u
  [PASS] R_u^2 = -1
  [PASS] psi commutes with R_u (complex-linear)
  [PASS] epsilon anticommutes with R_u (antilinear)
  complex eigenvalues of psi on C^8: [-0.5-0.866025j -0.5-0.866025j -0.5-0.866025j -0.5-0.866025j
 -0.5-0.866025j -0.5-0.866025j -0.5-0.866025j  1. +0.j      ]
  [PASS] psi = diag(1, w, w, w, w, w, w, w), w = exp(-2 pi i/3)
  [PASS] O and psi(O) meet in the real line only (dim 8 + 8 - 15 = 1)
PART D  the same R^16 as O^2: Spin(9) of the last Hopf fibration
  [PASS] nine anticommuting gamma matrices on O^2 (Clifford relations)
  [PASS] R_u (the complex unit) lies in spin(9): residual 0.0e+00
  [PASS] psi does not preserve the Spin(9) structure (gamma residual 3.122)
  [PASS] eight orthonormal tangent fields on S^15 from the Clifford action
  dimension of the commutant of psi in spin(9): 15
  [PASS] commutant of psi in spin(9) has dimension 15 = g2 + u(1)
PART E  Der(O), its lift to S, and orbits on the unit sphere of Im S
  [PASS] dim Der(O) = 14
  [PASS] the diagonal lift is a derivation of S (defect 1.2e-15)
  [PASS] the diagonal g2 lies in spin(9) (max residual 1.9e-15)
  generic orbit of Aut(S)_0 = G2 on S^14: dimension 11 of 14
  [PASS] Aut(S) is not transitive on S^14 (orbit dimension 11)
  [PASS] G2 is transitive on S^6 (orbit dimension 6)
PART F  Radon--Hurwitz: consistent tangent fields on S^(2^n - 1)
   n   sphere    dimension   fields rho(2^n)-1   parallelisable
   1   S^1              1                    1   yes
   2   S^3              3                    3   yes
   3   S^7              7                    7   yes
   4   S^15            15                    8   no
   5   S^31            31                    9   no
   6   S^63            63                   11   no
   7   S^127          127                   15   no
   8   S^255          255                   16   no
  [PASS] fields equal dimension only for S^1, S^3, S^7
  [PASS] rho(16 m) = rho(m) + 8 (Bott period)
SUMMARY: 30/30 PASS   (seed 20261130)
```

## 9. Proposals for JS (not written to the ledgers)

- **STRUCTURAL, proposed.** The composition ladder to the fourth rung: the sedenions are not
  alternative, their norm is not multiplicative, two generic elements generate the whole
  algebra, one generic element generates a copy of C at every rung, and nothing further is lost
  at the fifth. Imported mathematics, verified here.
- **STRUCTURAL, proposed.** S = (R + Im O) x R^2 with Aut(S) = G_2 x S_3 acting factorwise; a
  rotation by theta in the R^2 factor on Im O has automorphism defect |exp(3 i theta) - 1|. With
  R_u as complex unit, psi = diag(1, w^7) on C^8, epsilon is complex conjugation, and the three
  halvings are three real forms. I have not found the defect formula in the literature; it may
  be known. VERIFY-CITE before any priority is implied.
- **STRUCTURAL, proposed.** On R^16 = O^2, R_u lies in spin(9); psi lies outside Spin(9) and its
  commutant in spin(9) is g2 + u(1), of rank 3. Hence the family symmetry of the real sedenions
  cannot commute with G_SM, and the complexification (the fourth wire) is what makes it
  electroweak-blind.
- **CANDIDATE, proposed.** A label is a family of loops in which two links do not compose; what
  survives is the single link's clock; hence generations differ only in mass and mixing.
- **RHYME, proposed.** Section 7, both items, and the Clifford/Cayley--Dickson coincidence at
  sixteen in section 6.
- **Invalid route, proposed.** Literal Kaluza--Klein with fifteen real extra dimensions as the
  source of three generations: odd total dimension and no chirality; discrete isometries permute
  families and do not count them; Aut(S) is not transitive on S^14; a size brings a tower and
  moduli.
- **Paper, deferred.** If JS wants any of it in Paper 1: (i) one sentence in "The S^7 sector as
  internal structure" extending the ladder to the label; (ii) Adams 1962 and Bott periodicity
  cited beside `prop:termination`; (iii) in `sec:sedenions-flavour-not-force`, check the wording
  "commutes with every gauge action" against the third STRUCTURAL item, since the direct product
  gives G_2-commuting only. Not drafted.

## 10. Citations

Batch `bib/kaluza_klein_fifteen_sedenion_refs_2026-11-30T0130.bib`, nine entries, metadata
verified against Crossref this session, all VERIFY-SUPPORT (none was read; each claim is from
memory and is recorded in the batch). VERIFY-CITE, no batch entry: Witten, "Fermion quantum
numbers in Kaluza--Klein theory", Shelter Island II proceedings (1983/1985); Atiyah and
Hirzebruch, "Spin-manifolds and group actions" (1970). Already in the library and used:
`baez2002octonions`, `brown1967generalized`, `eakinsathaye1990automorphisms`, `adams1960hopf`.

## 11. Files

- `knowledge/sessions/kaluza_klein_fifteen_sedenion_2026-11-30T0120.md` (this note)
- `scripts/kaluza_klein_fifteen_sedenion_2026-11-30T0120.py` (new)
- `bib/kaluza_klein_fifteen_sedenion_refs_2026-11-30T0130.bib` (new, not imported)
- No .tex, references.bib or ledger changes. Nothing built, nothing committed.
