# Reading note: Szangolies, "Quantum Advantage needs Multiple Perspectives"

2026-12-15T0726, Fable session, at JS's request ("read ... and tell me your
thoughts"). Source: `~/Documents/physics_papers/szangolies_2611.06497v2.pdf`,
arXiv:2611.06497v2 [quant-ph], 13 Nov 2026, 27 pages. Read in full (text
extraction; reference list skimmed). Preprint, not peer reviewed. The paper
carries a generative-AI disclosure for sections 4 to 6. No script: nothing
numerical is claimed here. Nothing in Paper 1 changed.

## 1. What the paper proves

Setting: quantum computation by state injection, odd-prime qudits and
continuous variables (CV), Weyl or quadrature measurements, contexts =
Lagrangian subspaces.

- Prop. 2, Prop. 6: no beable algebra inside L(H) holds two non-commuting
  Weyl operators, for any state (the commutator is invertible).
- Def. (C1)-(C5), "classical system": a commutative von Neumann algebra C
  with faithful normal state p and context maps pi_L that agree on overlaps
  (C3), reproduce Born (C4), and are linear, u_a u_b = u_{a+b} across
  contexts (C5).
- Thm 3, Prop. 4, 5 (qudits); Thm 8, Prop. 11, 15 (CV): a classical system
  exists iff the Wigner function is non-negative, and it is then the
  phase-space algebra with the Wigner measure, unique up to trivial
  extension. The CV proof is Bochner's theorem.
- Thm 12, Prop. 13: (C1)-(C4) alone iff noncontextual. With Booth, Chabaud
  and Emeriau 2022 this is Wigner non-negativity for M >= 2 modes.
- Lemma 18, 19: for a von Neumann algebra O and vector psi, "ZFC-satisfiable
  in psi" (Ozawa 2023) iff O restricted to the cyclic subspace of psi is
  commutative. Lemma 18 removes separability from one direction.
- Prop. 20, 21: a state has a satisfiable representation iff noncontextual;
  a linear one iff Wigner non-negative.
- M = 1: the Fock state |1> is Wigner-negative and has a noncontextual
  model; what fails is linearity (q and p get r, q + p gets sqrt2 r). The
  author identifies (C5) with von Neumann's additivity assumption.
- Sec. 6.2: the Boolean algebra of the CV classical system is the random
  algebra; the hidden variable is Solovay's random real. For qudits the
  algebra is atomic and forcing adds nothing.

## 2. Assessment

- The mathematics I followed holds: Thm 3, Thm 8, Lemma 18, Lemma 19 checked
  on reading. Not independently verified line by line.
- The simulation content is imported: Howard et al. 2014, Delfosse et al.
  2017, Mari and Eisert 2012, Booth et al. 2022. The author says the qudit
  model "is essentially the model underlying the simulation algorithm" of
  Veitch et al. Stripped of the logic, the headline is "advantage needs
  contextuality" in settings where that was known.
- "ZFC" does no work. The criterion covers Delta_0 theorems only, and the
  proof of Lemma 18 uses two propositional tautologies (distributivity).
  "Every ZFC theorem holds in psi" is "the logic is Boolean on what psi can
  reach". The author concedes that reference to Ozawa's characterisation is
  "superfluous" given a classical system.
- The undecidability link is motivation, not proof. The introduction's
  argument (1-random outcomes are undecidable) is called heuristic by the
  author, and the Lawvere argument of the 2018 paper is set aside ("it is
  sufficient to allow for the answers ... to be (1-)random"). No theorem
  here runs from self-reference or incompleteness to contextuality.
- Necessary, not sufficient, and not for qubits. Multi-qubit stabiliser
  circuits are state-independently contextual (Peres-Mermin) and classically
  simulable. So "multiple perspectives" does not give advantage, and the
  equivalence the paper rests on fails for the qubit.
- My inference, not in the paper: satisfiability does not compose. |1> has a
  satisfiable representation; |1> x |1> has Wigner function W1(a) W1(b),
  negative where one factor is, so by Booth et al. it is contextual and has
  none. Linearity (C5) is the property that survives the tensor product.
  Prop. 17 quietly asks for the linear version "in its factors".

## 3. Bearing on the framework

- Paper 1 already cites `szangolies_j_2018` (epistemic horizons, Lawvere)
  beside `szangolies2025standardmodel`. This paper is the same author's
  follow-up on the logic side and should be cited where the 2018 one is, if
  JS wishes.
- `what_is_a_quantum_state.tex` line 281 wishes "someone had proved that
  self-reference implies negative probabilities". This paper does not. It
  proves negativity iff no single linear Boolean model (and contextuality
  iff no single Boolean model), in two settings. The arrow from
  self-reference to "no single Boolean model" is still owed.
- `app:fanout-boundary`: Lemma 19 is a state-relative statement of where
  bivalence holds, "the algebra is commutative on what the state reaches".
  That is the relative notion JS raised on 2026-12-12 (properties measured),
  with a proof behind it. It supports the corollary's "Boolean-bivalently
  meaningful" and the refinement F3.
- Finding F2 (Mind Projection): the paper's two tiers are the licence
  condition. First-tier indefiniteness "can always be attributed to
  ignorance about which world obtains"; second-tier cannot. Jaynes's
  ignorance reading is exact iff a satisfiable representation exists.
- `op:negativity-indistinguishability` item (v): "contextual iff every
  coherent Born-reproducing amalgamation of the context models fails to be
  satisfiable" is a proved statement of the form sought, for the context
  label, in CV. It does not mention records or Gram matrices; the
  translation is not made.
- The single qubit: the paper's M = 1 case warns that for a single system a
  noncontextual model always exists and only additivity fails. Paper 1's
  single-qubit Born derivation should not lean on contextuality; this is
  consistent with the ledger entry (U(1)-invariance, not Gleason).
- Qubits are the framework's register and the case the paper cannot treat.
  Its suggested route is Kirkwood-Dirac negativity for rebits (Thio et al.,
  their ref. 72, not read). That is the framework's own currency
  (`arvidssonshukur2024kirkwood`).
- RHYME only: countable transitive models and Loewenheim-Skolem appear, as
  in the Skolem-Chaitin thread; random forcing as "adding a record".

## 4. Proposed entries (for JS; nothing written)

- **STRUCTURAL** (imported, Szangolies 2026 preprint; support: read in
  full): for quadrature or odd-prime Weyl measurements, a state admits one
  commutative algebra carrying all contexts coherently and linearly iff its
  Wigner function is non-negative; without linearity, iff it is
  noncontextual; and "ZFC-satisfiable in psi" iff the algebra is commutative
  on the cyclic subspace of psi.
- **CANDIDATE**: the FANOUT boundary's bivalence criterion is Lemma 19 read
  on the record algebra. Stands or falls with a translation between record
  Gram matrices and satisfiable representations, not attempted.
- **RHYME**: random forcing as the formation of a record.

## 5. Citations

Batch `bib/szangolies_multiple_perspectives_refs_2026-12-15T0726.bib`, one
entry, `szangolies2026quantum`, metadata from the PDF's own title page and
arXiv stamp (no DOI; not Crossref-checkable). Not imported. Owed and not
read: Ozawa 2023 (EPTCS 394), Booth et al. 2022, Thio et al.; all
VERIFY-CITE if used.
