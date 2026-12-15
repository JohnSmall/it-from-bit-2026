# Can the framework derive the splitting of its two heavy steriles?

Date: 2026-11-30T2220. Fable session, at JS's prompt: "think about whether the
framework can derive the sterile splitting". Script:
`scripts/sterile_splitting_degenerate_pair_2026-11-30T2220.py` (seed 20261130,
Convention A, numpy plus mpmath at 60 digits for the 1e-14 splitting; 21/21
checks pass; exact stdout in section 10). Batch:
`bib/sterile_splitting_refs_2026-11-30T2225.bib` (fifteen entries, not imported).
Extended 2026-11-30T2240 at JS's instruction with section 9, the LZ event and
the stability of the steriles, and Part H of the script.
Nothing in Paper 1 was changed. All ledger entries below are proposals.

## 0. Verdict

Conditionally yes, and the answer is small. If the two steriles are the two
all-same handedness assignments (all-L and all-R, which the sedenion section
identifies with the fixed plane of psi) and the sterile mass has one mechanism
and not two, the bare pair is exactly degenerate. The seesaw then splits it by
an amount fixed by the light masses alone:

    Delta M = (m_3 - m_2) [1 + k (ln(mu_0/M) + c)],   k = M^2/(8 pi^2 v^2) = 5.4

with v = 174.1 GeV. The tree term is 41 meV (48 meV on the paper's own table
values), independent of every Yukawa parameter. The bracket is the one-loop
term; mu_0 is the scale at which the pair is exactly degenerate and c is a
finite constant of order one that I have not computed. For mu_0 between the
matching scale and the Planck mass the splitting lies between 0.04 eV and
8 eV, so Delta M / M is between 1e-14 and 2e-12.

What the framework does not supply is a symmetry that forces the degeneracy.
S_3 does not. The argument rests on a reading of the paper's own sentence
about the global flip, and on a count of sterile modes that differs from the
one in the K_3 note. Both are flagged below.

Three problems for the framework came out of the same calculation (section 6).

The pair cannot be the dark matter and cannot be the source of the LZ event
(section 9): the splitting is four to seven orders too small, both steriles
decay within 1e-14 s, and nothing scatters one into the other.

## 1. What is on file

- Paper 1 (`predictions_section`, `particle_zoo_section`): two heavy sterile
  partners near the matching scale, roughly 3.6 TeV; rank-two seesaw; m_1 = 0;
  normal ordering. No M_1, M_2. "Whether its Majorana mass is best read as
  such, or admits a Dirac reading, we leave open." Ledger status CANDIDATE.
- `op:sterile-count`: two or three a-chiral modes, open.
- K_3 note (`knowledge/project-docs/k3_obstruction_chirality_sterile.md`,
  section 8.5): the count of two is argued as "one with H-level structure and
  one with O-level structure", the C level being trivial. The note itself
  calls this the weakest link.
- Sedenion section (`sec:sedenions-promotion`): "The sterile class is the
  S_3-invariant sector --- the fixed line of psi, spanned by the real axis and
  the doubling unit". Candidate status in the paper.
- Particle-zoo section: "The two all-same assignments, all-L and all-R, form
  one class because the global flip exchanges particle and antiparticle".
- Sphaleron note, sections 18 and 19 (2026-09-21): resonant leptogenesis at
  3.6 TeV needs Delta M / M of about 1e-6 to 1e-7; the splitting is "owed"
  from `op:matching-scale`; JS to rule Majorana or Dirac.
- `knowledge/invalid_routes.md`: no logged route concerns the sterile sector.

## 2. S_3 does not make the pair degenerate (STRUCTURAL)

Part A. The fixed space of Brown's psi in the sedenions is the plane spanned
by 1 and u, two real dimensions. On it psi is the identity and the doubling
involution epsilon is diag(+1, -1). So the two sterile directions carry the
trivial and the sign representation of S_3, not its two-dimensional one.
S_3-invariance forbids the cross term in a mass form on the plane and leaves
the two diagonal masses free. The rotation of the (1, u) plane, which would
force them equal, is not an automorphism of the sedenions (defect 0.69). An
automorphism fixes 1, so this could not have been otherwise.

So the algebra's symmetry gives two unrelated masses. A degeneracy has to
come from somewhere else.

## 3. Where a degeneracy can come from (CANDIDATE)

Read the two modes as N+ (all-L) and N- (all-R), exchanged by the global
flip. In the sedenion picture these are the two eigen-directions 1 +- iu of
the complex unit on the fixed plane, exchanged by epsilon, and the epsilon-even
and epsilon-odd combinations are the directions 1 and u.

The most general flip-symmetric mass form is

    M N+ N-  +  (mu/2) (N+ N+ + N- N-).

The first term pairs each assignment with its flip. It is the Dirac reading,
and it is what every other fermion of the framework has, a mass between two
flip-related assignments. It is also the only reading under which the paper's
sentence is true: all-L and all-R are particle and antiparticle only if the
mass pairs them. The second term pairs each assignment with itself. It is the
K_3 note's "self-closing geodesic", the Majorana reading.

Part B: the eigenmasses are |M + mu| and |M - mu|. The pair is degenerate
exactly when Re(M conj(mu)) = 0, in particular when either term is absent. A
bare splitting needs both mechanisms at once with non-orthogonal phases, and
then it is 2|mu| or 2|M|, whichever is smaller, a free number.

The framework has one scale and, so far, one story for the sterile mass. On
that footing the bare pair is degenerate under either reading. This is the
whole of the argument and it is an economy argument, not a theorem. It also
answers the Majorana-or-Dirac question in an unexpected way: with one
mechanism the two readings are the same physics, a pseudo-Dirac pair, and
they differ only by a rephasing of the Yukawa couplings.

The count is the exposed link. Under the K_3 note's count (an H-level mode
and an O-level mode) the two steriles sit on different rungs, nothing relates
them, and the splitting is as underivable as a generation hierarchy. The two
counts make different predictions, which is a way to choose between them.

## 4. The splitting the seesaw induces (STRUCTURAL given the degeneracy)

Part C. With M_R = M times the identity and two steriles, the heavy masses
are M plus the eigenvalues of Re(m_D^dagger m_D)/M. In the Casas--Ibarra
parametrisation m_D^dagger m_D = M R* diag(m_2, m_3) R^T with R a complex
rotation by z = x + iy. The real angle x is an orthogonal change of basis and
drops out. For the imaginary part,

    Re(m_D^dagger m_D)/M = diag(m_2 cosh^2 y + m_3 sinh^2 y,
                                 m_2 sinh^2 y + m_3 cosh^2 y),

and the difference is (m_3 - m_2)(cosh^2 y - sinh^2 y) = m_3 - m_2. The
hyperbolic identity is where the independence comes from: making the Yukawas
larger raises both heavy masses together.

The script checks this without the expansion, by a 60-digit Takagi
factorisation of the full five-by-five mass matrix at the physical scales, for
six draws of x, y, the Dirac phase and the Majorana phase, with y up to 4
(Yukawas enlarged by e^4). In every draw the light spectrum is (0, m_2, m_3)
and Delta M / (m_3 - m_2) - 1 is below 3e-11; the residue grows as
cosh(2y) m/M, the next order. A control with a bare splitting of 1e-10 shows
the bare term simply adds, so the relation is special to the degenerate pair.

| input | m_2 (meV) | m_3 (meV) | Delta M (meV) | Delta M / M |
|---|---|---|---|---|
| observed splittings as quoted in Paper 1's table | 8.66 | 49.50 | 40.84 | 1.13e-14 |
| Paper 1's own predicted masses | 1.6 | 50 | 48.4 | 1.3e-14 |

The same relation is in the literature for the minimal linear seesaw, which
is this model in the N+, N- basis: Antusch, Cazzato and Fischer quote
Delta M = 0.0416 eV for normal ordering. That figure is from memory and the
abstract does not state it: VERIFY-SUPPORT on `antusch2019resolvable`.

## 5. The loop term, and what is still owed (CANDIDATE)

Part D. The Yukawa couplings renormalise the heavy mass matrix,
16 pi^2 dM_R/dt = H^T M_R + M_R H with H = y^dagger y (coefficient from
memory, VERIFY-SUPPORT on `antusch2002running`). For a degenerate pair this
is 2 M Re H, and Part E confirms that the eigenvalues of Re H differ by
(m_3 - m_2) M / v^2. So the loop term has the same matrix structure as the
tree term and only rescales it:

    Delta M = (m_3 - m_2) [1 + k (ln(mu_0/M) + c)],  k = M^2/(8 pi^2 v^2) = 5.415.

At 3.6 TeV the loop coefficient is larger than the tree term, because
M^2/v^2 = 428 beats 8 pi^2. The tree relation alone is therefore not the
answer; the answer is the tree relation times a bracket of order one to two
hundred.

| degeneracy scale mu_0 | ln(mu_0/M) | Delta M (c = 0) | Delta M / M |
|---|---|---|---|
| M = 3.6 TeV | 0 | 0.041 eV | 1.1e-14 |
| 10 M | 2.30 | 0.55 eV | 1.5e-13 |
| Planck mass | 35.76 | 7.9 eV | 2.2e-12 |

Two things are owed before this is a number and not a band.

1. The scale mu_0. The divergence means the degeneracy is not protected by
   any symmetry of the Standard Model plus steriles, so the framework has to
   say at which scale its flip-pairing is exact. Its ladder has only two
   candidates, the matching scale and the Planck mass. The paper's language
   ("the scale at which the Cayley--Dickson fibre geometry becomes exact")
   points at the matching scale, which gives the bottom of the band.
2. The constant c, the finite one-loop pole-mass difference of a degenerate
   pair at mu_0 = M. It is a standard calculation and I have not done it. If
   mu_0 = M the prediction is (m_3 - m_2)(1 + 5.4 c), so c of order one
   changes the answer by a factor of several.

## 6. Problems this exposes

**6a. Exact psi-invariance gives one massive neutrino and no mixing.** Part
F. The steriles are fixed by psi and the three generations are permuted by
it. A psi-invariant Yukawa coupling then joins both steriles to the single
combination (1,1,1)/sqrt3 of the generations. The two Yukawa vectors are
parallel and the light mass matrix has rank one, not two: m_2 = 0 as well as
m_1. Under the full S_3 the sign-representation sterile, the direction u,
decouples entirely, since the permutation representation contains no sign
representation. And (1,1,1)/sqrt3 is an eigenvector of every circulant, so
if the charged-lepton mass matrix is the circulant of the triality form the
one massive neutrino is a single charged-lepton flavour and there is no
leptonic mixing at all. So m_2, both mixing angles and the coupling of the
second sterile all measure the breaking of psi in the neutrino Yukawas. This
is the leptonic form of the finding in the GIM note of 2026-11-16 (the
quark circulants commute, so mixing needs a frame S_3 cannot give). The
framework has no account of that breaking, and the sterile splitting
inherits it only through m_2 and m_3, which is why it could be derived
without one.

**6b. The neutrino table mixes two spectra.** Part G. The triality form with
alpha = sqrt2 and theta = 126.365 degrees, scaled to
Delta m^2_31 = 2.5e-3 eV^2, gives m_1 = 0.225 meV, m_2 = 1.620 meV,
m_3 = 50.001 meV and Delta m^2_21 = 2.57e-6 eV^2. Those are the m_2, m_3 and
Delta m^2_21 of Paper 1's Table tab:neutrino, which also prints "m_1 = 0
(exact), structural". The source note
(`fermion_mass_geodesic_calculation.md`, section 5.1) has "m_1 ~ 0.2 meV".
A rank-two seesaw and a three-term triality form are different spectra; the
table takes m_1 from one and the rest from the other. The paper should say
which it means. If the triality form is meant, m_1 is not zero and three
steriles are needed; if the rank-two seesaw is meant, the triality form does
not apply to neutrinos as it stands and `op:neutrino-splitting` should say
so.

**6c. Two counts of two.** The K_3 note counts an H-level and an O-level
mode; the sedenion section counts the directions 1 and u of the fixed plane;
this note counts all-L and all-R and identifies them with 1 +- iu. The last
two agree. The first does not, and it is the one `op:sterile-count`
inherited. The degeneracy needs the second.

## 7. Leptogenesis: the earlier requirement is met, the mechanism is not

The sphaleron note asked for Delta M / M below about 1e-6 to 1e-7. The
derived splitting is inside that by more than four orders at every mu_0
(Part D). The earlier figure is an upper bound: the true resonance is at
Delta M of order Gamma, and Part E shows the pair sits near it without
tuning. Both Delta M and Gamma are proportional to y^2, so their ratio is
8 pi v^2/M^2 = 0.059 times (m_3 - m_2)/mt_i at tree level, between 0.05 and
0.28 at y = 0, and larger by the bracket of section 5.

But the same alignment that makes the splitting calculable kills the
asymmetry. The heavy mass basis is the one that diagonalises Re H, so
Re H_12 = 0 in it (Part E, 1e-16). The resonant CP asymmetry is proportional
to Im(H_12^2) = 2 Re H_12 Im H_12 unflavoured, and to
Re(H_12) Im(y*_a1 y_a2) flavoured once the two self-energy terms are added at
equal masses. Both vanish. What is left is the non-resonant residue, 2e-14
over the draws, against 6e-7 to 6e-6 needed.

This is the known result. Gonzalez Felipe, Joaquim and Nobre study exactly
this model, the Standard Model with two degenerate right-handed neutrinos
split by running, and conclude "the produced baryon asymmetry turns out to
be smaller than the experimental value" (abstract; body not read,
VERIFY-SUPPORT). The published ways out are three right-handed neutrinos
(Branco et al. 2006, abstract only) or supersymmetry (Turzynski 2004,
abstract only). The framework excludes the second, and the first costs
m_1 = 0.

A misalignment from the charged-lepton Yukawas is the only source left
inside the framework. Its parametric size is y_tau^2/(16 pi^2) = 6.6e-7
times a logarithm or a thermal factor and times the resonance factor. That
is the order of the asymmetry needed, and I draw no conclusion from it: the
coefficient is not computed, with mu_0 = M there is no logarithm, and the
published verdict for a long logarithm is that it falls short. Recorded as
owed, not as a prospect.

Lepton-number violation in sterile decays follows the same ratio:
R = Delta M^2/(2 Gamma^2 + Delta M^2) is 0.001 to 0.04 for mu_0 = M
(a Dirac-like pair, B - L nearly a surviving record) and 0.98 to 1.00 for
mu_0 at the Planck mass (Majorana-like). So mu_0 also decides the question
the high-temperature note left with JS. None of this is observable at a
collider: the active-sterile mixing is 1e-14 unless y is large.

## 8. Proposed ledger entries (JS to enter or not)

- **STRUCTURAL** For two steriles with an exactly degenerate bare mass and
  m_1 = 0, the heavy splitting induced by the seesaw at tree level is
  Delta M = m_3 - m_2, independent of all Yukawa parameters. Verified by
  60-digit Takagi factorisation at physical scales to 3e-11. In the
  literature for the linear seesaw (VERIFY-SUPPORT).
- **STRUCTURAL** On the fixed plane of psi the group S_3 acts as trivial plus
  sign; it leaves two free masses; the plane's rotation is not an
  automorphism. S_3 does not make the steriles degenerate.
- **CANDIDATE** The two steriles are the all-L and all-R assignments, the
  directions 1 +- iu of the fixed plane; with one mass mechanism the bare
  pair is degenerate and the sterile is pseudo-Dirac;
  Delta M = (m_3 - m_2)[1 + 5.4 (ln(mu_0/M) + c)], 0.04 eV to 8 eV.
- **STRUCTURAL** With a degenerate bare pair the resonant CP asymmetry
  vanishes at leading order, flavoured and unflavoured, because the mass
  basis diagonalises Re H. The framework's sterile pair does not give the
  baryon asymmetry by the standard resonant mechanism.
- **OPEN** `op:sterile-splitting` (proposed). PASS: a statement of the scale
  mu_0 at which the flip-pairing is exact, and the finite constant c, giving
  Delta M with no fitted input. FAIL: a bare splitting put in by hand; any
  route that relates the two steriles by S_3 (closed by section 2); any
  route through a unification scale.
- Problems for the framework's approach, for Paper 1's use: 6a, 6b, 6c.
- Proposed for `invalid_routes.md`: "sterile degeneracy from S_3" (the two
  directions are trivial and sign, not the doublet), and "resonant
  leptogenesis from the degenerate pair at leading order" (alignment).

VERIFY items: `antusch2019resolvable` (the 0.0416 eV figure, from memory);
`antusch2002running` (the coefficient of the running, from memory);
`gonzalezfelipe2004radiatively`, `branco2006enlarging`,
`turzynski2004degenerate` (abstract only); `pilaftsis2004resonant`,
`casas2001oscillating`, `frampton2002cosmological` (metadata verified, body
not read). The PMNS angles in the script (0.307, 0.56, 0.022) are from
memory and nothing depends on them. The 174.10 GeV is v/sqrt2 for
v = 246.22 GeV.

## 9. The LZ event and the stability of the steriles (added 2026-11-30T2240)

JS's reason for asking about the splitting: "there's a new paper out about
dark matter which has resulted in a cascade of papers. It identifies a single
event at about 270KeV which might be the mass difference between two states
of a dark matter particle. But in our framework sterile neutrinos do not
interact at all."

### 9a. What the event is

Known to this session only through the arXiv abstracts of seven follow-up
preprints of September 2026, read 2026-11-30. The LUX-ZEPLIN collaboration's
own paper was not found and not read: VERIFY-CITE on the primary source.

- One nuclear-recoil-like event, LZ230616, at 248 +- 23 (stat) +- 23 (sys)
  keV (McCabe, abstract). The 270 keV figure is the upper edge of the
  extended search window, not the event's energy (Dent and Newstead,
  abstract: "has extended its nuclear-recoil search to 270 keV and reports a
  single nuclear-recoil-like event ... at ~250 keV, in a region with
  negligible expected background").
- Read as inelastic dark matter: two nearly degenerate states, the scattering
  taking one to the other. Endothermic readings need a splitting "of order
  350 keV" for a 1.1 TeV Higgsino (Cheung, Kang and Kumar, abstract), pushed
  "close to the kinematic limit set by the escape speed of the halo" with an
  annual modulation above 50 per cent (McCabe). An exothermic reading
  releases the splitting as recoil energy and needs the heavier state to be
  cosmologically stable (Dent and Newstead).
- The models are pseudo-Dirac pairs at the TeV scale with electroweak
  charge: Higgsinos, vector-like doublets, a Majorana singlet mixed with a
  doublet. The transition is the off-diagonal Z current. Lee and Youn: "an
  electroweak-strength Z transition predicts thousands of events", so the
  rate has to be suppressed by mixing.
- One paper reads the event as elastic scattering through a light Majoron
  (Centelles Chulia et al.), tying it to lepton-number breaking.
- Significance figures (2.6 sigma, 3.4 sigma) came from a search summary and
  not from an abstract I read. Not to be quoted without the source.

It is one event. Nothing below depends on its being real.

### 9b. Three reasons it is not the framework's sterile pair

Part H of the script.

**Splitting.** The readings need 0.28 to 0.35 MeV. The derived band is 0.041
eV to 8 eV.

| splitting needed | delta / M at 3.6 TeV | over the derived band | bare mu / M that would be needed |
|---|---|---|---|
| 0.28 MeV | 7.8e-08 | 3.5e4 to 6.9e6 | 3.9e-08 |
| 0.30 MeV | 8.3e-08 | 3.8e4 to 7.3e6 | 4.2e-08 |
| 0.35 MeV | 9.7e-08 | 4.4e4 to 8.6e6 | 4.9e-08 |

A splitting of that size needs both mass mechanisms of section 3 present at
once, with a ratio of 4e-8 between them put in by hand. That is the FAIL
condition proposed for `op:sterile-splitting`.

**Stability.** The Yukawa couplings that give the light masses make both
steriles decay. The width is Gamma_i = mt_i M^2/(8 pi v^2), total width into
lepton plus Higgs and the gauge modes, formula from memory. The smaller
effective mass is mt_1 = m_2 cosh^2 y + m_3 sinh^2 y, which is at least m_2
for every value of the Casas--Ibarra angle. So the bound does not depend on
the Yukawa parameters:

| quantity | value |
|---|---|
| smallest possible width of either sterile | 0.147 eV |
| longest possible lifetime | 4.5e-15 s |
| as a fraction of the age of the universe | 1.0e-32 |
| effective mass a sterile would need for a Hubble-time lifetime | below 8.9e-35 eV |

Paper 1 already says this in `op:sterile-gravity` ("with a seesaw-size
coupling at 3.6 TeV it thermalises the channel at T ~ M and decays it within
1e-15 s, so that channel is recorded at birth and at death and is not dark
matter, while a stable relic needs a coupling small enough to leave no
record after its production"). What this note adds is that the statement
holds for both steriles at any Yukawa couplings, because m_2 is not zero,
and the number for "small enough": a stable sterile contributes less than
1e-34 eV to any light neutrino mass. A sterile is either a seesaw partner or
a dark-matter candidate, never both. In my chat reply to JS I said the paper
does not make the stability point. That was wrong; it does, in
`op:sterile-gravity`.

**Coupling.** JS's point. An inelastic event needs a vertex that takes one
state to the other on a nucleus. The LZ models have it because their pairs
carry weak isospin and the Z current is off-diagonal between the two
Majorana states. The framework's steriles are singlets by construction, "a
frame labelling with no opposite-handedness pair ... blind to every gauge
gate". Their only contact with matter is the Yukawa coupling, and the
resulting active-sterile mixing is theta^2 = 1.4e-14. The charge that would
play the Z's role for our pair, the handedness sign h of section 3, is not
gauged.

### 9c. What a stable invisible sterile costs

Part F found that under exact S_3 the sign-representation sterile, the
direction u, decouples completely: y_u = 0. That state is stable and
interacts with nothing, which is JS's description. The price is that the
light mass matrix has rank one, so m_2 = 0, against the measured solar
splitting. The alternatives:

- Two modes, both coupled: m_1 = 0 and m_2 as observed, no stable sterile,
  no dark-matter candidate in the sterile sector. This is what Paper 1's
  predictions section asserts.
- Two modes, one decoupled by exact S_3: a stable invisible sterile, m_1 =
  m_2 = 0. Excluded by data.
- Three modes, two coupled and one decoupled: the Boyle--Finn--Turok
  arrangement, which Paper 1 already cites. It keeps m_1 = 0 and gives a
  stable sterile, and `op:sterile-count` would have to come out as three
  with one of them protected. The fixed plane of psi has only two real
  directions, so the sedenion reading does not obviously have room for it.

A decoupled sterile raises `op:sterile-gravity` at full strength: it writes
no record at all after production, and has no production mechanism either.
The boundary note of 2026-09-21
(`knowledge/project-docs/boundary_gravity_of_unrecorded_matter_2026-09-21T1300.md`)
is where that question lives. JS's ruling there, whether the 3.6 TeV steriles
are stable or the leptogenesis pair, now has a sharper form: the pair is
neither. It is unstable (this section) and it does not give leptogenesis at
leading order (section 7).

### 9d. If the event hardens

The inelastic readings put new electroweak multiplets at about 1 TeV. The
framework predicts no new physics between the electroweak scale and the 3.6
TeV matching scale (`op:matching-scale`, the desert prediction), and no
particle outside its four classes. A confirmed Higgsino-like doublet at 1.1
TeV would refute the desert prediction. This is the same logical type as
R(D(*)) in the lepton-universality note. The framework's reading of the
event as it stands: not our steriles; either background, or a dark-matter
particle and a mediator the framework does not contain.

### 9e. Things not to build on

- 0.30 MeV / 3.6 TeV = 8.3e-08 lies inside the 5.6e-08 to 5.6e-07 that the
  2026-09-21 note gave as the bound for resonant leptogenesis. One number
  matched to a range, no mechanism, and the range itself was crude. Not a
  RHYME. Recorded so it is not rediscovered as a result.
- The LZ models are pseudo-Dirac pairs at the TeV scale and section 3 makes
  our steriles a pseudo-Dirac pair at 3.6 TeV. The resemblance stops there:
  theirs are doublets with a gauged off-diagonal current.
- The K_3 note, line 279, says of the two 3.6 TeV steriles that "their
  cosmological abundance should match dark matter density". That is a
  fossil: Paper 1 demoted it on 2026-07-04 and this section shows it cannot
  hold. The note is not edited; this is the superseding statement.

### 9f. Proposed entries added by this section (JS to enter or not)

- **STRUCTURAL** With two steriles and m_2 non-zero, each has width at least
  m_2 M^2/(8 pi v^2) = 0.147 eV at M = 3.6 TeV, whatever the Yukawa
  parameters. Neither is stable. A sterile with a Hubble-time lifetime
  contributes less than 1e-34 eV to the light masses.
- **STRUCTURAL** Exact S_3 decouples the sign-representation sterile and
  forces m_2 = 0; a stable sterile and a second light mass cannot both come
  from a pair.
- Problem for the framework's approach: the sterile sector as it stands has
  no dark-matter candidate, and a third mode has no obvious place on the
  fixed plane of psi.
- Exposure: confirmation of the LZ event as TeV-scale electroweak inelastic
  dark matter would refute the desert prediction.
- Proposed for `invalid_routes.md`: "the 3.6 TeV seesaw pair as dark matter"
  and "the LZ 248 keV event as a transition between the two steriles".

VERIFY items for this section: the LZ collaboration paper (not found,
VERIFY-CITE); all seven preprints are abstract only; the total-width formula
is from memory.

## 10. Exact stdout

```
inputs: m_2 = 8.660 meV, m_3 = 49.497 meV, M = 3.6 TeV, v/sqrt2 = 174.10 GeV
PART A  the sterile sector in the sedenions: what S_3 does to it
  [PASS] Brown's psi is an automorphism of S (defect 1.1e-16), psi^3 = 1
  dimension of the fixed space of psi: 2
  [PASS] the fixed space of psi is the plane spanned by 1 and u
  epsilon on the plane (basis 1, u): [[1.0, 0.0], [0.0, -1.0]]
  [PASS] on the plane psi = 1 and epsilon = diag(+1, -1): trivial + sign of S_3
  S_3-average of a random symmetric mass form: [[-0.6664, 0.0], [0.0, 0.1311]]
  [PASS] S_3 forbids the cross term and leaves two free masses: no degeneracy from S_3 alone
  [PASS] turning the (1, u) plane is not an automorphism (defect 0.69): the SO(2) that would force degeneracy is not in Aut(S)
PART B  one mass mechanism or two: N+ = all-L, N- = all-R, epsilon swaps them
  mass form M N+N- + (mu/2)(N+N+ + N-N-); eigenmasses |M + mu|, |M - mu|
     |mu|/|M|   phase(mu/M)   (M_1 - M_u)/|M|
            0     0.0000      0.000000e+00
        0.001     0.0000      2.000000e-03
        0.001     1.5708      2.220446e-16
          0.3     1.0000      3.140830e-01
            1     1.5708      2.220446e-16
           50     0.4000      1.842066e+00
  [PASS] Takagi values of the pair are |M + mu| and |M - mu|
  [PASS] the pair is degenerate iff Re(M conj(mu)) = 0: either mechanism alone gives exact degeneracy
PART C  degenerate bare pair: the splitting the seesaw itself induces
   x = Re z   y = Im z   delta   alpha    light m_2, m_3 (meV)     Delta M (meV)   Delta M/(m_3 - m_2) - 1
     2.7409     0.00    2.901   3.187     8.6603  49.4975       40.837221      -1.63e-14
     4.2827     0.50    5.051   5.731     8.6603  49.4975       40.837221      -2.55e-14
     5.6620     1.00    3.769   4.640     8.6603  49.4975       40.837221      -6.15e-14
     2.3991     2.00    4.246   4.574     8.6603  49.4975       40.837221      -4.46e-13
     2.2582     3.00    4.423   0.638     8.6603  49.4975       40.837221      -3.30e-12
     2.5916     4.00    0.380   5.368     8.6603  49.4975       40.837221      -2.39e-11
  [PASS] light spectrum is (0, m_2, m_3) in every draw
  [PASS] Delta M = m_3 - m_2 in every draw, independent of the Yukawa parameters (to 1e-9)
  tree-level splitting: Delta M = m_3 - m_2 = 40.84 meV;  Delta M / M = 1.13e-14
  with the paper's own table values (m_2 = 1.6, m_3 = 50 meV): 48.4 meV
  control, bare splitting 1e-10: Delta M / M = 1.000037e-10 (the bare term dominates)
  [PASS] control: a bare splitting simply adds
PART D  the loop term and the scale at which the pair is degenerate
  one-loop running, 16 pi^2 dM_R/dt = H^T M_R + M_R H, H = y^dag y:
  Delta M = (m_3 - m_2) [1 + k (ln(mu_0/M) + c)],  k = M^2/(8 pi^2 v^2) = 5.415
     mu_0            ln(mu_0/M)   Delta M (c = 0)    Delta M / M
     M = 3.6 TeV        0.000        0.0408 eV     1.13e-14
     10 M               2.303        0.5500 eV     1.53e-13
     Planck mass       35.760        7.9489 eV     2.21e-12
  [PASS] the splitting lies between 4e-2 eV and 10 eV for every mu_0 from M to the Planck mass
  earlier bound for resonant leptogenesis (2026-09-21 note): Delta M / M <= 5.6e-07 to 5.6e-08
  [PASS] the derived splitting is inside that bound by more than four orders
PART E  width, resonance and the alignment that kills the leading CP asymmetry
     y     mt_1 (meV)  mt_2 (meV)  Gamma_1 (eV) Gamma_2 (eV)  DM/Gamma_1  DM/Gamma_2   |Re H12|/rt(H11 H22)  theta^2 max
    0.00      8.660      49.497   1.473e-01   8.421e-01   2.77e-01   4.85e-02      1.1e-16     1.2e-14
    0.50     24.452      65.290   4.160e-01   1.111e+00   9.82e-02   3.68e-02      6.5e-18     1.6e-14
    1.00     88.982     129.819   1.514e+00   2.209e+00   2.70e-02   1.85e-02      1.7e-17     3.2e-14
    2.00    773.674     814.511   1.316e+01   1.386e+01   3.10e-03   2.95e-03      2.4e-17     2.2e-13
    3.00   5845.243    5886.080   9.944e+01   1.001e+02   4.11e-04   4.08e-04      6.2e-17     1.6e-12
    4.00  43321.023   43361.860   7.370e+02   7.377e+02   5.54e-05   5.54e-05      7.9e-17     1.2e-11
  [PASS] in the heavy mass basis Re H_12 = 0, and the effective masses differ by m_3 - m_2
  [PASS] so Im(H_12^2) = 0 and Re(H_12) Im(y*_a1 y_a2) = 0: the resonant CP asymmetry vanishes at leading order, flavoured and unflavoured
  Delta M / Gamma at y = 0 is set by 8 pi v^2/M^2 = 0.0588 times (m_3 - m_2)/mt_i
  largest non-resonant residue |Im(y* y H_12)|/(16 pi H_11) over the draws: 2.4e-14
  parametric size of a tau-Yukawa misalignment, y_tau^2/(16 pi^2) = 6.6e-07 (coefficient not computed)
  lepton-number-violating fraction R = DM^2/(2 Gamma^2 + DM^2), y = 0:
     mu_0 = M       R_1 = 0.037   R_2 = 0.0012
     mu_0 = Planck  R_1 = 0.999   R_2 = 0.9780
PART F  what exact psi-invariance does to the Yukawa couplings
  Z_3-invariant Yukawa (steriles fixed by psi), columns:
    [0.1454-1.3556j 0.1454-1.3556j 0.1454-1.3556j] [-1.1416+0.7111j -1.1416+0.7111j -1.1416+0.7111j]
  [PASS] exact psi: both steriles couple only to (1,1,1)/sqrt3, light mass matrix has rank 1
  [PASS] exact S_3: the sign-representation sterile (direction u) decouples entirely (|y_u| = 4.2e-17)
  [PASS] (1,1,1)/sqrt3 is an eigenvector of every Hermitian circulant: under exact psi the one massive neutrino is a single charged-lepton flavour
PART G  the paper's own light spectrum: triality form against m_1 = 0
  triality form, alpha = sqrt2, theta = 126.365 deg, scaled to Delta m^2_31 = 2.5e-3 eV^2:
    m_1 = 0.225 meV, m_2 = 1.620 meV, m_3 = 50.001 meV; Delta m^2_21 = 2.57e-06 eV^2
  [PASS] the triality form gives m_1 = 0.23 meV, not zero: it is not the rank-two seesaw spectrum
PART H  the LZ 248 keV event: splitting, stability, coupling (added 2026-11-30T2300)
  splitting the inelastic readings need (follow-up preprints): 0.28 to 0.35 MeV
     delta (MeV)   delta/M at 3.6 TeV   over derived band (8 eV .. 0.041 eV)    bare |mu|/M needed
       0.28        7.78e-08           3.5e+04 .. 6.9e+06                 3.9e-08
       0.30        8.33e-08           3.8e+04 .. 7.3e+06                 4.2e-08
       0.35        9.72e-08           4.4e+04 .. 8.6e+06                 4.9e-08
  [PASS] the event's splitting exceeds the derived band by more than four orders at every mu_0
  September bound for resonant leptogenesis: 5.6e-08 to 5.6e-07; 0.30 MeV / 3.6 TeV = 8.3e-08 lies inside it (one number, no mechanism)
  stability.  Gamma_i = mt_i M^2/(8 pi v^2), and mt_1 = m_2 cosh^2 y + m_3 sinh^2 y >= m_2:
     smallest possible width of either sterile: 0.1473 eV
     longest possible lifetime: 4.47e-15 s = 1.0e-32 of the age of the universe
  [PASS] both seesaw steriles decay within 1e-14 s whatever the Yukawa parameters: neither can be dark matter
     width needed for a lifetime of one Hubble time: 1.5e-33 eV, i.e. mt < 8.9e-35 eV
  [PASS] a stable sterile needs an effective mass below 1e-30 eV: it gives no neutrino mass
     exact S_3 (Part F): y_u = 0 exactly, so the u sterile is stable and the light matrix has rank 1 (m_2 = 0)
  coupling.  active-sterile mixing theta^2 = m/M = 1.4e-14; no vertex takes one sterile to the other on a nucleus

21/21 checks passed
STERILE SPLITTING DEGENERATE PAIR: PASS
```
