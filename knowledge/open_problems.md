# Open problems

<!-- Seeded 2026-09-10 from the Claude web project memory exported 2026-09-09.
     Unlabelled: status labels are John's to apply. Append-only. -->

## Formal open-problem documents

Each states a conjecture with explicit PASS/FAIL criteria. Full text in
`project-docs/`.

- `project-docs/appendix_continuity_open_problems_2026-07-17.tex` — 
- `project-docs/fermion_topology_open_problems.md` — The Standard Model from Three Entangled Bloch Spheres
- `project-docs/open_problem_adelic_mass_constraints.md` — Open Problem: Adelic Constraints on Particle Masses from Division Algebra Structure
- `project-docs/open_problem_asymptotic_freedom.md` — Open Problem: Asymptotic Freedom from Entanglement Class Flow
- `project-docs/open_problem_entanglement_to_physics_2026-05-03T1307.md` — Open Problem: The Dual Direction — Outstanding Problems in Entanglement Classification via the Particle-Physics Dictionary
- `project-docs/open_problem_hopf_frobenius.md` — Open Problem: Compositional Completeness as a Corollary of Adams' Theorem
- `project-docs/open_problem_qudit_degeneration.md` — Open Problem: Geometric Degeneration of Qudit State Spaces as a Consequence of the Division Algebra Constraint

Also: `project-docs/fermion_topology_open_problems.md` and
`project-docs/appendix_continuity_open_problems_2026-07-17.tex`.

## 2026-09-10 — carried over from the project memory

### Named in the overview as outstanding

- Complete John's four framing prose sections to finalise Paper 1 for arXiv submission
- Bridge test resolving the K3 Class-4 / psi-fixed line housing seam
- Patch remaining fossils in `fermion_topology_table.py` and `fermion_topology_open_problems.md` §5.2
- Echo and verify sedenion_zero_divisor_scan_2026-08-31.py output
- Newtonian limit computation for Paper 2 (op:p2-newton)
- Email Andrei Khrennikov leading with the complementarity reframe and Tsirelson-as-ramification correspondence (p-adic/adelic session deliverable)
- Mendeley import with dedupe checks for multiple RIS batches
- Label mapping for four master-file section labels (`sec:hopf`, `sec:born`, `sec:fanout`, `sec:contextuality`) in the Jaynes appendix; two `%% PAPER2` / `%% PAPER3` comments await companion-paper citation keys
- Notebook T: extend Cayley-Dickson constructor to trigintaduonions to settle ℤ/2 vs S₃ branch dichotomy by construction
- `op:baryon-contact` (proton stability via quartic ε(qqq)ℓ structure): tied to op:heunen-functor Hopf-Frobenius machinery
- Attic rename of `entanglement_classes_section_2026-06-08.tex` once main.tex `\input` is confirmed

### Flagged against current work

- Active work centres on the sedenion framework: zero-divisor structure, G₂-orbit, colour dictionary, sterile sector, and the D4 arena of four-qubit entanglement
- A sedenion session (August 2026) produced double-verified Python scripts (seed-locked, Convention A Cayley-Dickson), session notes, RIS batches, and a D4-ledger addendum
- One script (sedenion_zero_divisor_scan_2026-08-31.py) remains unechoed
- A housing seam between the K3 document's Class-4 placement and the psi-fixed line placement requires a bridge test
- The up-quark mass paragraph in `masses_section` was patched (2026-08-24) to remove a GHZ–W interference fossil, replaced with cross-algebra excursion / comparability condition language consistent with `op:up-quark`
- Fossils flagged but not yet patched: the following paragraph's "two-per-cent W component"; entries in `fermion_topology_table.py` and `fermion_topology_open_problems.md` §5.2

### Paper 2

- Paper 2 ("Spacetime from the FANOUT Boundary") has a compilable skeleton
- The gravitational wave energy objection is answered: Isaacson averaging scale = chart re-emergence scale
- Seven open problems are priced; next computation is the Newtonian limit (op:p2-newton)

## 2026-09-11 -- op:koide-delta sharpened (see sessions/koide_delta_gap_2026-09-11T1600.md)

- **OPEN** Derive delta = 2/9 rad. PASS: a mechanism that returns
  a value inside delta = 0.2222248 +/- 0.0000063 rad (PDG 2024; the tau mass
  sets the band) with no fitted input. FAIL: any route that ends in a rational
  multiple of pi, an inverse trigonometric function of a simple algebraic
  number, or a round-sphere holonomy -- these are excluded by the scan and by
  notebook M. Constraint: the answer is a rational number of radians, which
  points at a flat structure with rational periods (the S1 fibre) rather than
  the round Hopf connection the problem is currently phrased around. Four
  routes closed; see invalid_routes.md, 2026-09-11.
- Parameter count, for the headline claims: the charged-lepton sector has no
  fitted dimensionless parameter and one matched one (delta). The paper's
  "zero adjustable dimensionless parameters" is made consistent with this in
  the 2026-09-11 patch; the count returns to zero only when op:koide-delta
  closes.

## 2026-09-11 -- op:koide-delta restated in the paper's own construction (see sessions/koide_flat_direction_2026-09-11T1900.md)

- **OPEN** op:koide-delta, restated: derive Re(u_1 u_2 u_3) =
  cos(2/3) for the three off-diagonal unit octonions of the democratic J3(O)
  element, equivalently the Bargmann invariant 3 delta = 2/3 of three mutually
  unbiased generation states (prop:koide-jordan). PASS: a value of 3 delta
  inside 0.6666743 +/- 0.0000188 rad with no fitted input. FAIL before
  checking: any route ending in an algebraic e^{i delta}. Constraint: the u_i
  must be exponentials exp(theta_i n_i) of rational multiples of imaginary
  units, with angles summing to 2/3 in the coplanar case; the flat structure
  is non-compact in the direction that carries the phase, and the number is an
  area or a length in natural units. Supersedes the 2026-09-11 entry above in
  its phrasing of "the S1 fibre" as the flat structure. Eight routes closed in
  all; see invalid_routes.md, both 2026-09-11 sections.
- **OPEN** The QED problem: an exact tree-level 2/9 at the pole
  masses must survive corrections of relative size alpha_em/pi, which would
  move delta by about 5e-4 rad (eighty sigma) unless they cancel in the
  combination the Z3 form sees. Any derivation inherits this; cf. Sumino 2009
  (VERIFY-CITE). No PASS/FAIL yet beyond the band itself.

## 2026-09-23 -- notebook T settled (see notebooks/notebook_T_trigintaduonion_automorphisms_2026-08-27.md)

- *Settled, supersedes* the 2026-09-10 carried-over item "Notebook T: extend
  Cayley-Dickson constructor to trigintaduonions to settle Z/2 vs S_3 branch
  dichotomy by construction". Notebook T (2026-08-27, pure numpy, Convention A
  recursion) verified Brown's order-three map and the doubling involution as
  exact automorphisms at rungs 3, 4, 5 and 6 (worst residual 1.1e-16), the S_3
  relations, the direct product with the lifted S_3, and dim Der(A_n) = 0, 3,
  14, 14, 14 for n = 1..5: over R the branch is S_3 at every rung >= 4 and the
  identity component stays g_2 from the octonions onward. Re-run 2026-09-23 at
  JS's instruction, output byte-identical
  (`notebooks/notebook_T_output_2026-09-23_rerun.txt`), final line
  `NOTEBOOK T: PASS`. Brown's equality Aut(A_{n-1}) x S_3 = Aut(A_n) is cited,
  not computed; the notebook verifies the inclusion, the product structure and
  the derivation count. Parts B and C of the same notebook are what the
  invalid_routes entry of 2026-09-12 rests on. Closed by JS, 2026-09-23.

## 2026-11-21 -- from the mass-gap thread, parked (see sessions/mass_gap_relationship_cost_2026-11-21T0800.md)

Entered at JS's instruction, 2026-11-21; to be revisited, not for Paper 1
beyond naming the problems.

- **OPEN** `op:qcd-scale` restated: derive g_s at the 3.6 TeV matching
  scale; the hadronic scale then follows by dimensional transmutation. PASS:
  alpha_s(3.6 TeV) inside 0.0784 +/- 0.0010 (two-loop from alpha_s(M_Z) =
  0.1180(9); the band is an estimate and needs a four-loop check) with no
  fitted input. FAIL: any rule already closed on 2026-10-30, and g_s^2 = 1
  asserted without a mechanism.
- **OPEN** The hypercharge ultraviolet completion without grand unification.
  Hypercharge is not asymptotically free, and the announced existence proof
  (OpenAI, 2026-10-26, unpublished) completes the Standard Model by a
  grand unified theory, which the framework excludes. PASS: a stated
  mechanism that bounds the hypercharge coupling at every scale the
  framework owns without a unifying group. FAIL: any route that introduces
  a unification scale.
- **OPEN** The gap in QCD with quarks: the string breaks, there is no area
  law, and the lightest state is the pion. The framework has no account of
  chiral symmetry breaking in this thread. No PASS/FAIL yet.

## 2026-12-11 -- negativity as witness of an unrecorded label (see sessions/indistinguishability_mind_projection_2026-12-11T0715.md, section 16)

Entered at JS's instruction, 2026-12-11.

- **OPEN** `op:negativity-indistinguishability`. De Barros and Holik (2020)
  argue from indistinguishability to a signed probability space and do not
  show the converse. Setting: a finite label L acted on by a permutation
  group, a measured sector S, record states in the complement with Gram
  matrix G (G = 1 a full record, |G_ij| = 1 none), and the Kirkwood--Dirac
  values of L-labelled histories over a stated class of circuits and boundary
  conditions. Let N(G) be the supremum over boundary conditions of the
  negative mass. PASS: a theorem with (i) N(G) = 0 iff G = 1; (ii) N monotone
  in the off-diagonal moduli of G; (iii) N maximal iff |G_ij| = 1 for all
  pairs, the state on S then spanning a one-dimensional representation of the
  permutation group; (iv) a stated treatment of the fermion sign, for which
  the two-particle instance has N = 0 at every G; (v) the context label of a
  CHSH scenario exhibited as an instance, so that a positive contextuality
  index certifies an unrecorded label without reference to particle exchange.
  FAIL before checking: any statement whose conclusion is exchange symmetry
  of the state on the measured sector (vacuous for pure states, false for
  mixed); any statement that holds for product states; any statement that
  needs the particles to be of one species. FAIL on checking: a bosonic
  circuit in the class with G != 1 and N = 0, or maximal N with some
  |G_ij| < 1. Known: (i) and (ii) for two bosons at a beam splitter
  (`scripts/negativity_to_indistinguishability_2026-12-11T1157.py`, 12/12).
  Not known: N particles, where G carries triad phases; (iv); (v).
