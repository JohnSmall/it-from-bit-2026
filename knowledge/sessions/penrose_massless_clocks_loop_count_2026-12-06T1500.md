# Penrose: no mass, no clocks, no rulers. What it does to the loop count

Fable session, 2026-12-06T1500. JS's prompt: "according to Roger Penrose a
universe with no mass has no clocks and no measuring sticks, meaning time and
scale lose physical meaning. That implies that our idea of measuring time by
counting the closure of CTCs would be related to mass. Think deeply about this
and report back."

Script: `scripts/penrose_massless_clocks_loop_count_2026-12-06T1500.py`
(seed 20261206, numpy and mpmath, 26/26, stdout in section 12). Batch:
`bib/penrose_massless_clocks_refs_2026-12-06T1515.bib` (not imported).
Nothing in the paper, the ledgers or the library was changed. Labels follow
the ledger's vocabulary. Sources for each statement are given where it is
made: paper, ledger, session note, or outside literature.

## 0. Verdict

Yes, and more tightly than the prompt supposes. Three things are established
here and one is corrected.

1. *The correction.* In Paper 1 time is not counted by closed timelike
   curves. Since the 2026-11-30 patch a tick is "a turn of a helix, not a
   closed curve": a cycle closed in the clock's own state space and open in
   the world. The closed curves count *spacelike* separation
   (`sec:comp-distance`, second paragraph). Penrose's remark has two halves,
   clocks and measuring sticks, and they land on the paper's two counts
   separately. Both turn out to need mass, and the same mass.
2. *Mass is the exchange rate of both counts.* For a particle of mass $m$ the
   complex surprisal of propagating across an interval is linear in the
   interval with slope $mc/\hbar$: one radian of phase per reduced Compton
   time on the timelike side, one nat of real surprisal per reduced Compton
   wavelength on the spacelike side, and the factor $i$ between the two is
   the square root of the sign of the interval. For a massless field the
   surprisal is logarithmic: a change of scale shifts it by a constant, there
   is no count on either side of the cone, and only the cone itself is
   recorded. This is Penrose's statement in the paper's own currency.
   STRUCTURAL (textbook propagators, verified in Part A and Part B).
3. *The tick has a mechanism the paper already adopts.* The paper takes
   Penrose's zigzag picture of mass at the Higgs vertex. In that picture a
   massive worldline is made of null segments, each of which keeps no time,
   and the number of chirality reversals between two events is $mc^{2}\tau
   /\hbar$, the same at every velocity. Proper time is a count of reversals.
   The clock paragraph's "elementary periodic process needs no mechanism" can
   be replaced by the mechanism the paper uses forty pages later. STRUCTURAL
   as mathematics (Feynman's checkerboard; Jacobson and Schulman), CANDIDATE
   as the paper's reading. Part C.
4. *The ruler is a clock and two light rays.* The spacelike distance from $A$
   to $B$ is half the number of ticks, of a clock through $A$, that $B$ can
   neither cause nor be caused by, minimised over clocks. That gives the
   paper's "number of curves that would have to be closed" something to
   count, and it is in Compton wavelengths. CANDIDATE. Part D.

Where the framework parts from Penrose: he needs the universe to *lose* its
masses in the remote future, and says the electron is "the real problem". The
framework cannot help him there, since its masses are structural. It offers a
different end: the clockwork survives and the register runs out. CONJECTURE,
section 8.

Three problems for Paper 1 are exposed (section 10): the real and imaginary
parts are assigned the opposite way round to the propagator; the Compton
clock the paragraph cites was contested and a single mass has no observable
phase; and the zigzag is cited to the wrong book.

## 1. What Penrose says, read at source

Source read: R. Penrose, "Before the Big Bang: an outrageous new perspective
and its implications for particle physics", Proceedings of EPAC 2006,
Edinburgh, pp. 2759--2762 (paper THESPA01, fetched from the conference site
2026-12-06 and read in full). The passages that carry the claim:

> "And the greater the temperature, the more irrelevant the rest masses of
> the particles involved will become, so these particles are effectively
> massless near the Big Bang. Now, massless particles (of whatever spin)
> satisfy conformally invariant equations. I am going to suppose that the
> interactions between these massless entities are also described by
> conformally invariant equations. [...] With such conformal invariance
> holding in the very early universe, the universe has no way of 'building a
> clock'. So it loses track of the scaling which determines the full
> space-time metric, while retaining its conformal geometry."

> "the universe 'forgets' time in the sense that there is no way to build a
> clock with just conformally invariant material. This is related to the
> fact that massless particles, in relativity theory, do not experience any
> passage of time."

and, on what the remote future needs:

> "More serious, for CCC, is how to get rid of massive fermions and massive
> charged particles. It is not too unconventional to assume that protons
> will ultimately decay, or even that there is one variety of neutrino that
> is massless, but the real problem lies with electrons. [...] A much more
> satisfying possibility, from my own perspective, is that the electron's
> mass will eventually decay away".

He also notes that "the conformal structure contains 9 out of the 10
components of the metric, the overall scale providing, in effect, the 10th".
The fuller argument, with the step $E = h\nu = mc^{2}$ making every stable
massive particle a clock, is in *Cycles of Time* (2010), which was not read
in this session: VERIFY-CITE for chapter and page.

Two things to notice. The claim is about *equations*: no mass parameters and
conformally invariant interactions. And it is a statement about what can be
*built*, which is the paper's operational stance exactly.

## 2. What is already on file

- Paper 1, `sec:comp-distance`, first paragraph (patched 2026-11-30): a clock
  is a periodic process and a register; the elementary process is the
  Compton phase of the free-particle action; "A massless particle has no
  such phase: its worldline is null, its proper time is zero, and it keeps
  no clock of its own". So the paper already contains the first half of
  Penrose's remark, uncited to him.
- `knowledge/project-docs/records_causal_structure_high_temperature_2026-09-20T1400.md`
  section 3 and
  `knowledge/project-docs/gravity_planck_scale_high_temperature_2026-09-20T1800.md`
  section 4: "above the electroweak crossover there is no proper time" and
  gravity keeps its conformal half only. CANDIDATE, for Paper 2.
- `knowledge/sessions/thermal_masses_crossover_correction_2026-10-08T2200.md`:
  that was too strong. The defensible sentence is "above the crossover no
  particle has a clock of its own; every clock is the bath's, with rate
  proportional to $T$; the phase is scale-free in the limit $T\gg\mu_{H}$,
  broken by the running and by $\mu_{H}$". This is also the right correction
  to Penrose's early-universe premise, and it was reached here before his
  text was read: the interactions are not conformally invariant, because
  the couplings run.
- `knowledge/project-docs/inflation_horizon_infinitude_2026-10-07T1200.md`:
  the primordial spectrum as a record of conformal structure, with Penrose
  named. Direction only.

None of these addresses the spacelike count, the mechanism of the tick, or
the remote future. Those are sections 3 to 8.

## 3. Mass prices both counts [STRUCTURAL; the reading CANDIDATE]

The clock paragraph starts from the free-particle action
$-mc^{2}\!\int\!d\tau$. Take the same action across the light cone. The
amplitude for a particle of mass $m$ to connect two events with interval
$\sigma = c^{2}t^{2} - x^{2}$ is, at leading order for large separation,
$\exp(-i\,mc\sqrt{\sigma}/\hbar)$. The paper's complex surprisal
(`sec:born-cost-ledger`) is $S = -\ln\psi = -\ln|\psi| - i\arg\psi$. Then:

- timelike, $\sqrt{\sigma} = c\tau$: $S = i\,mc^{2}\tau/\hbar$ plus a
  logarithm. Pure phase, growing by one radian per $\hbar/mc^{2}$.
- spacelike, $\sqrt{\sigma} = \pm i s$, decaying branch: $S = ms c/\hbar$
  plus a logarithm. Pure modulus, growing by one nat per $\hbar/mc$.

Where each term comes from: the linear term is the action, which is $m$
times the length of the path; the $i$ is the square root of the sign of
$\sigma$ and nothing else; the logarithm is the spreading in four
dimensions and is the same for every mass. Part A checks this on the exact
Wightman function, $m K_{1}(ms)/4\pi^{2}s$ continued through the cone to
$i m H^{(2)}_{1}(m\tau)/8\pi\tau$: the spacelike slope of $\mathrm{Re}\,S$
is $m + 3/2s$ to $4\times10^{-5}$, the timelike slope of $\mathrm{Im}\,S$ is
$m$ to $4\times10^{-5}$, the spacelike phase is zero, and the timelike
modulus carries no linear term.

So the paper's two counts are one function, and its unit is the reduced
Compton length of whatever is propagating. The paper's "one bit per curve"
then has a size: one bit of spacelike surprisal is $\ln 2 = 0.693$ reduced
Compton wavelengths. That number is a consequence of the paper's
definition and the propagator, not a prediction.

Now set $m = 0$. Part B: the function becomes $+1/4\pi^{2}s^{2}$ outside the
cone and $-1/4\pi^{2}\tau^{2}$ inside. The surprisal is $\ln(4\pi^{2}s^{2})$.
A dilation by $\lambda$ shifts it by $2\ln\lambda$ at every separation, a
constant, which is to say unobservable; for a massive field the same
dilation shifts $S$ by an amount that grows with $s$. Nothing is counted on
either side of the cone. The only structure left is where $S$ diverges and
where its imaginary part jumps, and that is the cone. A massless field
records the conformal structure and no scale. This is Penrose's sentence,
derived in the paper's currency rather than asserted.

One curiosity, recorded and not built on: inside the cone the massless
amplitude is the negative of the outside one at every interval, so its
surprisal has imaginary part exactly $\pi$, which is what
`sec:born-cost-ledger` calls an anti-event ("an imaginary part of half a
turn"). RHYME at most.

Fence. This uses the Minkowski interval as given, so it is no progress on
`op:comp-metric`, which asks for the signature to follow from the counting.
What it shows is that if the counting is to reproduce the propagator, the
unit of the count is a Compton length and a massless sector supplies none.

## 4. The tick is a chirality reversal [STRUCTURAL as mathematics; CANDIDATE as the paper's reading]

The paper adopts Penrose's zigzag picture twice (`sec:rh-singlets` in the
quantum-numbers section and the Higgs vertex in `sec:interactions`): a
massive fermion is a left-handed and a right-handed massless particle, each
continually turning into the other, the Higgs vertex being the gate that
does it. The clock paragraph does not use this. It should, because the
zigzag is a clock whose parts keep no time.

Feynman's checkerboard is the zigzag in one space dimension: paths made of
null steps, with amplitude $(i\epsilon m)^{R}$ for a path with $R$ reversals.
Count the paths from the origin to a point reached by $P$ steps one way and
$Q$ the other. Those with $2k-1$ reversals number
$2\binom{P-1}{k-1}\binom{Q-1}{k-1}$, which for large $P$, $Q$ is
$2(PQ)^{k-1}/(k-1)!^{2}$. Each reversal carries $\epsilon m$. The terms of
the sum therefore depend on $P$ and $Q$ only through
$\epsilon^{2}m^{2}PQ = (m\tau/2)^{2}$, since $4\epsilon^{2}PQ = t^{2}-x^{2}$.
That is where the Lorentz invariance of the count comes from: the number of
ways to place reversals on the two null directions depends on the product
of the two null lengths, and the product of the null coordinates is the
interval. The sum is $J_{0}(m\tau)$ with the factor $i$ and $I_{0}(m\tau)$
without it, and the terms that carry it sit at $R \approx m\tau$.

Part C verifies this exactly (closed-form counts checked against
brute-force enumeration, then lattices up to two million steps): at
$m\tau = 20$ the mean number of reversals is 20.51 at rest and 20.51 at
$v = 0.98$, the spread across five velocities is 0.005, the odd class
matches $m\tau I_{1}/I_{0} + 1$ to 0.005, and with the $i$ the sum is
$J_{0}(m\tau)$ to 0.3 per cent, a lattice effect. With $m \to 0$ the mean
falls to one, the least a lattice path can have.

Honest limits. The "mean" is defined with real weights, which is Kac's
telegraph process; with the true weights $i^{R}$ there is no probability
distribution and the statement is about which terms dominate the sum, which
is how Jacobson and Schulman put it (VERIFY-SUPPORT: their abstract was not
available and the body was not read; the result $R \approx mT/\gamma$ is
quoted from memory, and Part C reproduces it independently). The
checkerboard is $1+1$ dimensional; in $3+1$ the zigzag is Penrose's
two-spinor form of the Dirac equation and the counting has no equally clean
path sum. And the reversals of a free particle are not individually
recorded: they are the reversible clockwork. A tick in the paper's sense is
still a *recorded* cycle.

What this buys the paper: the sentence "The elementary periodic process
needs no mechanism" can be replaced by its mechanism. A massive particle is
a null path made to return; each leg keeps no time; proper time is the
number of returns; and the rate of return is the mass, set at the Higgs
vertex. Part E checks the kinematics: a null zigzag of width $L$ returns
after proper time $2L$ in every frame, and a set of null momenta has a rest
frame exactly when they are not all parallel. So the precise form of JS's
surmise is: *mass is a null path that returns, and time is the count of
recorded returns.* A photon in flight never returns and counts nothing.

This also says what a closed timelike curve is by comparison. Three cases:
a null line, which returns nowhere, counts nothing and is massless; a null
zigzag, which returns in space and not in time, a helix, and counts proper
time; and a curve that returns in time as well, which the paper counts as
one non-computable bit. The tick and the closed curve are the same kind of
object, a return, differing in whether the return is recorded. That is
close to what JS's sentence was reaching for. CANDIDATE as a reading; it
adds no new mathematics.

## 5. The ruler is a clock and two light rays [CANDIDATE]

Penrose's second half is "no measuring sticks". The paper defines the
spacelike distance between two events as "the number of such curves that
would have to be closed to make them causally connected", and does not say
how to count them. Here is a count.

Let a clock pass through $A$, and let $B$ be spacelike to $A$. The last tick
of the clock that can signal $B$ lies a proper time $\tau_{1}$ before $A$;
the first tick that $B$ can signal lies $\tau_{2}$ after. Every tick between
those two is causally unrelated to $B$: for each of them an antitelephone
to $B$ would close a loop, in the paper's phrase. Radar gives
$\tau_{1}\tau_{2} = s^{2}/c^{2}$ for every clock through $A$, so
$\tau_{1}+\tau_{2} \ge 2s/c$ with equality for the clock at rest in the
frame where $A$ and $B$ are simultaneous. Part D: 2000 random clocks and
events, the product to $6\times10^{-14}$, the minimum ratio 1.000000.

So the spacelike distance is half the least number of a clock's ticks that
lie outside $B$'s cones:
$N = 2s/\lambda_{C}$, with $\lambda_{C} = h/mc$ the Compton wavelength of the
clock. The count is a number of would-be closed curves, as the paper says,
and it has a unit only because the clock has a mass. With no massive clock
the stretch of worldline between the two light rays still exists, as causal
order, but nothing on it is counted. That is "no measuring sticks" in the
paper's terms, and it is also the definition of the metre: a clock and
light.

It agrees with section 3 up to the factor that separates a count of cycles
from a count of nats ($2\pi$ per cycle on one side, $\ln 2$ per bit on the
other), which is the kind of factor `op:comp-metric` would have to fix.

## 6. What a mass is, for a count

If proper time is a count, then for one species alone the statement "its
mass sets its tick rate" is empty: it is the rate of its own ticks per its
own tick. What has content is a ratio. Two species carried along one
worldline accumulate counts in the ratio of their masses, whatever the
worldline (Part E, trivially). So in the framework's terms a mass is the
exchange rate between two counts, and only ratios of masses and counts are
facts. Three consequences.

- This is the right reading of the framework's own results. It derives
  mass ratios (the Koide entry of the ledger, ESTABLISHED) and takes one
  dimensional scale from outside. On this reading that is not a
  shortfall: one scale is a convention and cannot be derived by anyone.
  What remains owed is ratios to the other scales, $v/\Lambda_{\mathrm{QCD}}$
  and $M_{P}/v$ (`op:qcd-scale`, and the hierarchy named in the gravity
  note).
- A single mass eigenstate has no observable phase. Only a superposition of
  two energies, or two paths of different proper time, beats. The Compton
  clock of Lan et al., which the clock paragraph cites, was contested on
  exactly this ground (Wolf et al. 2011; Schleich, Greenberger and Rasel
  2013; both verified against Crossref, neither read: VERIFY-SUPPORT), and
  the experiment itself needed a frequency comb as the second reference
  (their abstract). The interference of a clock along two paths, visibility
  falling with the proper-time difference, is the clean version (Zych et
  al. 2011, abstract-level memory, VERIFY-SUPPORT). The paper's paragraph
  survives, because it already says the phase "accumulates reversibly" and
  becomes a step only when recorded, and a record is a comparison. But "the
  elementary periodic process needs no mechanism" overstates, and the
  citation should not be left to carry more than it can.
- Since 2019 the kilogram is defined by fixing Planck's constant, so a mass
  is by definition a frequency. Penrose's $E = h\nu = mc^{2}$ is now
  metrology. Common knowledge; no citation proposed.

## 7. Where Penrose's premise is weaker than it looks

His premise is about equations with no mass parameters. The framework's
notes already hold three qualifications, and they matter for how the paper
should phrase anything it takes from him.

- *Mass without a mass parameter.* Quantum chromodynamics with massless
  quarks has no mass parameter and is classically conformal, and it has a
  proton of nearly the observed mass. The scale comes from the running of
  the coupling. So "no mass in the equations" does not give "no clocks";
  "no bound state anywhere" does. This is the mass-gap thread's CANDIDATE
  entry in the ledger (2026-11-21), "all colour-only mass is the cost of
  made space", arriving from the other side: a relationship that confines
  is a null thing made to return, section 4's definition of a clock. The
  framework's reading of Penrose is therefore sharper than his own wording:
  *no clocks where nothing is bound.* (That the nucleon mass survives the
  chiral limit at roughly 0.87 GeV is from memory: VERIFY-SUPPORT.)
- *The bath is a clock.* The October correction stands. A thermal state has
  the scale $T$, every rate is $T$ times a coupling, and in an expanding
  radiation era $T \propto 1/a$, so the bath's count is conformal time. The
  hot early universe has a clock that reads conformal time and nothing that
  reads proper time. That is a more exact statement than "loses track of
  the scaling".
- *The couplings run.* Scale invariance is broken in every phase by the
  trace anomaly. Penrose's "I am going to suppose that the interactions
  [...] are also described by conformally invariant equations" is the
  supposition that fails, mildly, at every temperature.

## 8. The remote future: the framework does not supply what Penrose needs [CONJECTURE]

Penrose's cyclic cosmology needs the remote future to contain only
conformally invariant material. From the passage quoted in section 1 he
needs three things. The framework's position on each, with labels from the
ledger:

| Penrose needs | Framework | Status |
|---|---|---|
| one massless neutrino | $m_{1} = 0$ exactly | CANDIDATE (ledger, 2026-09-10) |
| protons decay | no trilinear vertex exists (no-leptoquark theorem); the quartic channel is `op:baryon-contact` | ESTABLISHED conditional; OPEN |
| the electron's mass decays away, or charge is not conserved | charge is the $U(1)$ of $S^{1}$ and is exact; lepton masses are fixed ratios times one scale | ESTABLISHED / CANDIDATE |

So the framework gives him the neutrino and refuses him the electron. A
framework in which mass is structural cannot let it fade. If the framework
is right, conformal cyclic cosmology does not go through in Penrose's form.
That is a fair, citable difference and not a point of contact.

What the framework has instead follows from its own definition of a clock,
and I think it is the more interesting statement. A clock is a periodic
process *and a register*. Penrose removes the process. The framework can
keep the process and lose the register. Each recorded tick has an entropy
price (the clock paragraph, citing Pearson et al.). A universe with a
positive cosmological constant has a finite entropy bound per causal patch,
the Gibbons--Hawking value: Part F gives $3.3\times10^{122}\,k_{B}$, or
$4.8\times10^{122}$ bits, for $H_{0} = 67.4$ and $\Omega_{\Lambda} = 0.685$.
So the number of ticks that can ever be recorded in one patch is bounded by
about $10^{122}$, whatever the masses are. When the patch reaches
equilibrium at the horizon temperature, $2.2\times10^{-30}$ K, every
massive species is cold against the bath by more than thirty orders (Part
F: $k_{B}T/m_{e}c^{2} = 3.7\times10^{-40}$, and $2.2\times10^{-32}$ against
the lighter massive neutrino), the stray electron Penrose worries about
still has its Compton phase, and nothing is left to copy it into. Its phase
accumulates and is never a tick.

The conjecture, for Paper 2 and not for Paper 1: *in the framework the
remote future loses time by exhausting records, not by losing mass; the
clockwork is eternal and the register is finite.* On the framework's rule
that a quantity with no record is not a fact (gravity note, section 4), the
scale of that universe then stops being a fact while its electrons are
still massive, which is Penrose's conclusion without his assumption.

Fences. This is the old "time ends at heat death" with the framework's
definition attached, and the finite bound is standard. Whether the
unrecorded state is *conformally* equivalent to anything, which is what a
cyclic matching needs, is not shown and I see no route to it: the electron's
equation is not conformally invariant whether or not anyone is counting.
Fluctuations and recurrences are ignored. No PASS/FAIL can be written yet,
so it is a CONJECTURE and not an OPEN entry.

## 9. Shape from the associative algebras, scale from the non-associative one [CANDIDATE]

*Corrected by section 13 (same day): the scale is the debt against the
selection, not a property of the octonionic rung. Read 13d before quoting this
section.*

Penrose's split of the metric, nine components of conformal structure and
one of scale, lines up with a division the paper already makes and does not
connect to it.

- The paper builds the *shape* of spacetime from the associative spheres:
  $S^{1}$ and $S^{3}$ are the only ones that can be rulers
  (`sec:three-dimensions`), and the Lorentz group arrives as
  $SL(2,\mathbb{C})$ acting on the Bloch sphere as the celestial sphere by
  Möbius maps (`sec:lorentz`). Möbius maps are conformal. Everything the
  paper derives there is conformal structure: the dimension, the signature,
  the cone, the group. No scale appears and none could, since the Lorentz
  group has none.
- The paper says "mass is associator-debt" (`sec:masses`), that the photon
  is massless because its direction is debt-free, and that $S^{7}$ "cannot
  serve as a ruler" because it is not associative.

Put together with sections 3 to 5: the sphere that cannot be a ruler is the
one that gives rulers their unit. The associative part of the tower fixes
the nine components; the associator fixes the tenth. A universe with no
associator-debt would have the paper's full spacetime and no size. That is
Penrose's massless universe, located in the paper's algebra.

Status CANDIDATE: it rests on the paper's own identification of mass with
associator-debt, which the masses section states and does not derive, and
on the reading of sections 3 to 5. It is a statement about which part of the
construction carries which part of the metric, and it is checkable in one
respect: nothing in `sec:three-dimensions` or `sec:lorentz` should depend on
a mass. I checked by reading; neither does.

A related standard result worth having beside it: the causal order of a
spacetime fixes its conformal structure (Hawking, King and McCarthy 1976;
Malament 1977), light rays and freely falling particles fix it up to
scale, and clocks supply the scale (Ehlers, Pirani and Schild 1972). The
causal-set slogan is "order plus number equals geometry" (Bombelli, Lee,
Meyer and Sorkin 1987, already batched). The framework's version is order
from the reversible sector and number from records. All four verified
against Crossref, none read in this session: VERIFY-SUPPORT.

## 10. Problems exposed in Paper 1

10a. *Real and imaginary are the other way round in the propagator.* The
paper says the spacelike bit "is carried by the imaginary part of the
complex information measure $S = -\ln|p| - i\theta$ [...]: computable
distance is counted in real units, non-computable distance in imaginary
ones". On the massive propagator it is the timelike interval that sits in
the imaginary part of $S$ (phase) and the spacelike interval that sits in
the real part (modulus), section 3 and Part A. The paper's own definitions
point the same way as the propagator: spacelike distance is defined as
"the number of bits that must be added", which is a real surprisal, and
`sec:born-cost-ledger` says the unrecorded, reversible cost is the
imaginary one, which is the Compton phase. Only the relative $i$ is used
for the signature, so the Minkowski conclusion survives; it is the choice
of which side is called imaginary that conflicts. The holography paragraph
(`sec:jacobson`) leans on the paper's choice: "an area is measured in the
square of those units, that is in negative information". With the
propagator's assignment a spacelike area is positive real surprisal and
that argument needs restating or dropping. It is already flagged there as
"the most speculative step in the section". Either the paper says that its
real unit is the action (phase count) and not the real part of $S$, or it
swaps the words. JS to rule.

10b. *The Compton clock.* Section 6: the Lan et al. result was contested,
and a lone mass has no observable phase. Suggest the sentence keep the
action and the phase, cite the zigzag for the mechanism, and say that the
phase is observable only against a second reference, which is what a
record is.

10c. *Wrong book.* [FIXED 2026-12-06T1815 at JS's instruction: see section 14.] `\autocite[628--632]{Penrose1994}` appears twice, for
the zigzag (`sec:rh-singlets`, and the Higgs vertex). The library's
`Penrose1994` is *Shadows of the Mind*, which has no such pages. The
zigzag picture is in *The Road to Reality* (2004), section 25.2, and those
are its page numbers as far as I remember: VERIFY-CITE, the book was not
opened. `\autocite[382]{Penrose1994}` for the tipped cone is plausibly
right for *Shadows* and was not checked either. A batch entry for *The
Road to Reality* is provided; the fix is a Zotero import and two key
changes, JS's to make.

10d. *Penrose is uncited where his point is made.* The massless clause of
the clock paragraph is his remark. The EPAC paper is read and batched.

## 11. Proposed entries (not written anywhere)

Ledger:

- **STRUCTURAL** For a field of mass $m$ the complex surprisal $-\ln W$ of
  the two-point function is asymptotically linear in the interval with
  slope $mc/\hbar$, imaginary on the timelike side and real on the
  spacelike side, the two being one function continued through the cone;
  for $m = 0$ it is logarithmic, a dilation shifts it by a constant, and
  the timelike side differs from the spacelike by exactly $i\pi$. Verified
  to $4\times10^{-5}$ and to working precision respectively.
- **STRUCTURAL** In the checkerboard path sum the number of reversals
  between two events is $m\tau$ independent of velocity, because the path
  counts depend on the two null lengths only through their product.
  Verified exactly; the sum with weight $i$ is $J_{0}(m\tau)$.
- **CANDIDATE** Mass is the exchange rate of both of the paper's counts: a
  tick is a recorded return of a null zigzag, and the spacelike distance
  from $A$ to $B$ is half the least number of a clock's ticks lying outside
  $B$'s cones, $2s/\lambda_{C}$. A massless sector carries causal order and
  no count.
- **CANDIDATE** The associative rungs fix the conformal structure of the
  paper's spacetime and the associator fixes its scale.
- **CONJECTURE** The remote future loses time by exhausting records
  (bounded by the de Sitter entropy, about $10^{122}$ per patch), not by
  losing mass. For Paper 2.

Open problems: an addition to `op:comp-metric`, not a new problem. PASS
should include: the count reproduces the massive propagator's surprisal,
linear with slope $mc/\hbar$ on both sides of the cone, with the factors
$2\pi$ and $\ln 2$ fixed. FAIL: any counting rule that assigns a scale to a
sector with no associator-debt.

Invalid routes, proposed:

- "Closed timelike curves count time." They count spacelike separation;
  ticks are helix turns. Recorded so the conflation is not rebuilt.
- "The framework supports conformal cyclic cosmology." It supplies the
  massless neutrino and refuses proton decay and a fading electron mass.

Paper text, for JS to decide, none applied: a clause citing Penrose at the
massless sentence; one sentence making the ruler a clock and two light
rays; the mechanism of the tick by reference to the zigzag; and the
rulings on 10a and 10c.

## 12. Script output (exact)

```
PENROSE, MASSLESS CLOCKS AND THE LOOP COUNT
seed 20261206, mpmath dps 40

Part A  massive scalar Wightman function, S = -ln W
   x = m*s or m*tau     d(Re S)/ds spacelike     d(Im S)/dtau timelike
       20                 1.075893463              0.9990655478
       50                 1.030147076              0.9998500786
      100                  1.01503713              0.9999625049
      200                 1.007509328              0.9999906253
      400                 1.003752338              0.9999976563
  [PASS] spacelike: Re S grows at rate m per unit length, plus (3/2)/s  (worst residual 3.71e-5 for m s >= 100)
  [PASS] timelike: Im S grows at rate m per unit proper time  (worst residual 3.75e-5 for m tau >= 100)
  [PASS] one function across the cone: K_1(iz) = -(pi/2) H^(2)_1(z)  (residual 0.0)
  [PASS] timelike modulus falls as tau^(-3/2): no linear real cost  (|W(200)|/|W(400)| = 2.8284371, 2^1.5 = 2.8284271)
  [PASS] spacelike phase is zero: no imaginary cost
   one nat of real surprisal per reduced Compton wavelength of spacelike
   separation; one radian of phase per reduced Compton time of proper time.
   one bit of spacelike surprisal = ln 2 = 0.693147 reduced Compton wavelengths

Part B  the massless limit
  [PASS] m -> 0 spacelike: W -> +1/(4 pi^2 s^2)  (ratio 1.0)
  [PASS] m -> 0 timelike:  W -> -1/(4 pi^2 tau^2)  (ratio -1.0)
  [PASS] massless: a dilation by lambda shifts S by 2 ln(lambda) at every separation  (shift 5.724401762)
  [PASS] massive: the same dilation shifts S by an amount that depends on s  (shifts 9.76708, 152.83, 1489.3)
  [PASS] massless: timelike and spacelike sides differ by a phase of exactly pi, at every interval  (|phase| = 3.14159265359)
   so a massless field records the cone (where S diverges and the sign flips)
   and nothing else: no count on either side of it.

Part C  checkerboard paths: reversals count proper time
  [PASS] closed-form path counts agree with brute-force enumeration (four cases)
   weight per reversal eps*m = 0.00005;  m*tau = 2 eps m sqrt(P Q)
   columns: mean R over all paths (real weights); mean R over paths that start
   and end in opposite directions, and its continuum value m tau I1/I0 + 1;
   the same paths summed with weight i per reversal, divided by 2iw J0(m tau)
         P         Q   velocity  m*tau   mean R all   mean R odd   continuum    i-sum / 2iw J0
    200000    200000   +0.0000    20.0    20.505364     20.49236     20.49341    1.0005201
    400000    100000   +0.6000    20.0    20.506579    20.492098     20.49341    1.0006502
    100000    400000   -0.6000    20.0    20.506579    20.492098     20.49341    1.0006502
     50000    800000   -0.8824    20.0    20.509002    20.491179     20.49341    1.0011056
     20000   2000000   -0.9802    20.0    20.510207    20.488108     20.49341    1.0026295
  [PASS] mean number of reversals equals m*tau to within one reversal, at every velocity  (m tau = 20, means 20.50536 to 20.51021)
  [PASS] the count is the same at v = 0 and v = 0.98: it depends on P*Q only  (spread 0.00484)
  [PASS] odd-class mean matches the continuum value m tau I1(m tau)/I0(m tau) + 1  (worst difference 0.0053)
  [PASS] with weight i per reversal the sum is the Bessel function J0(m tau): the Dirac kernel  (worst |ratio - 1| = 0.00263, a lattice effect of order k^2/P)
   zeros of J0 at m tau = 2.404826, 5.520078, ...: spacing tends to pi,
   so the amplitude changes sign once per half Compton period of proper time.
  [PASS] m -> 0: the mean number of reversals falls to 1, the least a lattice path between the endpoints can have  (mean R = 1.0 on a 60 + 60 lattice)

Part D  radar: the ruler is a clock and two light rays
  [PASS] tau1 * tau2 = s^2 for every clock through A  (2000 draws, worst relative residual 5.72e-14)
  [PASS] the stretch of the clock spacelike to B lasts tau1 + tau2 >= 2s  (minimum (tau1+tau2)/2s over draws = 1.000000)
  [PASS] equality when the clock is at rest in the frame where A and B are simultaneous
   count of a clock's ticks that B can neither cause nor be caused by,
   minimised over clocks through A:  N = 2 s / lambda_C  (lambda_C = h/mc).

Part E  counts, ratios, and when null things have a rest frame
  [PASS] two species carried along one worldline: N_mu / N_e = m_mu / m_e, whatever the path  (ratio 206.768283)
  [PASS] null momenta all parallel: invariant mass zero, no rest frame
  [PASS] null momenta not all parallel: invariant mass positive, a rest frame exists
  [PASS] a null zigzag of width L returns after proper time 2L in every frame: a timelike helix  (five boosts up to 0.99)

Part F  numbers
   species                       Compton frequency (Hz)   Compton wavelength (m)
   electron                      1.2356e+20               2.4263e-12
   proton                        2.2687e+23               1.3214e-15
   nu_2 (8.66 meV, Paper 1)      2.0940e+12               1.4317e-04
   nu_3 (49.5 meV, Paper 1)      1.1969e+13               2.5047e-05
  [PASS] electron Compton frequency is 1.2356e20 Hz
   de Sitter radius c/H_Lambda          1.658e+26 m   (H0 = 67.4, Omega_Lambda = 0.685)
   de Sitter entropy  pi R^2 / l_P^2    3.307e+122 k_B  =  4.771e+122 bits
   de Sitter temperature                2.198e-30 K   k_B T = 1.894e-34 eV
   k_B T_dS / m_e c^2                   3.706e-40
   k_B T_dS / m_nu2 c^2                 2.187e-32
   electron ticks in one Hubble time    5.657e+37
  [PASS] de Sitter entropy is of order 1e122 k_B
  [PASS] the horizon bath is colder than every massive species the framework has

26/26 checks passed
PENROSE MASSLESS CLOCKS LOOP COUNT: PASS
```

## 13. Addendum, 2026-12-06T1830: "the sphere that cannot be a ruler gives rulers their unit", expanded and corrected

JS asked for this sentence from the chat summary to be expanded. Doing so
shows that section 9 above put it too loosely. The corrected statement is
in 13d. Script: `scripts/ruler_unit_associator_selection_2026-12-06T1825.py`
(seed 20261206, Convention A, 8/8), stdout in 13g.

### 13a. What the paper's "ruler" is: a protractor [STRUCTURAL]

`sec:comp-distance` defines a spatial dimension as "a family of loops whose
transports compose associatively, which is a group law on a parallelisable
sphere". Look at what such a thing can and cannot carry. A group law says
how two transports combine into a third. It is a statement about
*composition*: which direction you face after turning twice. It contains no
number saying how far a transport goes. The elements of $S^{3}$ are
rotations, and a rotation is an angle; the boosts that `sec:lorentz` adds
are rapidities, which are angles too. The group that results,
$SL(2,\mathbb{C})$, preserves the interval, commutes with every dilation
$X\to\lambda X$, and acts on the sky by Möbius maps, which keep angles and
change areas (Part A: angles preserved to $3\times10^{-10}$ rad, local area
factors from 0.0015 to 87 across 200 draws). So what the associative rungs
deliver is the *conformal* geometry of spacetime: three dimensions, the
cone, the Lorentz group. In Penrose's count that is nine of the metric's
ten components. The paper calls it a ruler; it is a protractor. Nothing in
`sec:three-dimensions` or `sec:lorentz` mentions a length, and nothing
there could.

### 13b. Why the unit cannot come from the same place [STRUCTURAL as logic]

This is the part that makes the sentence more than a turn of phrase. The
paper's consistency demand on a ruler is that relays compose "whatever the
bracketing". For a group that means a relayed circuit closes exactly: go
round a triangle of transports and you are returned to where you began,
with nothing left over. Part B: inside one quaternion subalgebra the
residue of a relayed triangle is $9\times10^{-16}$.

A unit is the opposite kind of thing. A tick, in the clock paragraph's
words, is "a cycle closed in the clock's own state space and left open in
the world". To count, a circuit must leave something behind each time
round. A structure in which every circuit closes with no remainder has
nothing to count, and a structure in which circuits leave a remainder
cannot be a consistent network of relays. So the two jobs, fixing
directions and fixing a unit, cannot be done by the same structure. The
paper needs both, and its tower supplies exactly one structure of each
kind: associative rungs, where circuits close, and one rung where they do
not.

### 13c. The failure of $S^{7}$ is a displacement, and it is linear [STRUCTURAL]

What stops the seventh sphere being a ruler is the associator, and the
associator has a property the angles of 13a lack. Part B:

- a relayed triangle of unit octonions fails to close, and the gap is
  exactly the associator, $|((xy)z)\,\overline{(x(yz))} - 1| = |[x,y,z]|$,
  to $4\times10^{-16}$;
- with $u$ the selected unit and $a$ a unit orthogonal to it,
  $|[u,a,b]| = 2\,|b_{\perp}|$, where $b_{\perp}$ is the part of $b$ lying
  outside the quaternion subalgebra generated by $u$ and $a$ (500 draws,
  $2\times10^{-15}$);
- on basis units the magnitude is 0 on the 7 quaternionic triples and 2 on
  the other 28, the "uniform magnitude" the masses section reports.

So the debt is not an angle. It is linear in how far the third element
stands outside the associative subalgebra. `sec:comp-distance` already says
this in words: "a third link outside that subalgebra is seen by the network
exactly through its component outside it". The network of rulers sees the
octonionic directions as a displacement out of itself, and the paper calls
that displacement mass ("the associator carries an inverse length in
natural units, as a mass must"). The quantity that disqualifies $S^{7}$
from supplying directions is the one quantity in the construction that
behaves as an amount and not as a direction.

Fence: inside the algebra this displacement is still a pure number, a
fraction of the unit norm. It becomes a length in metres only through one
dimensional scale, which no algebra supplies (section 6).

### 13d. The correction: against the selection, not the rung [paper's own statement]

Section 9 said "scale from the non-associative one". Read against the
paper, that is wrong as it stands, and the paper has already said why
(register section, the paragraph beginning "One apparent paradox"): the
gluons are "natives of the non-associative rung" and massless; the
$W^{\pm}$ are "quaternionic in their group law" and massive. "Mass is a
debt against the selection, not a property of a rung." The debt is
incurred by whatever fails to preserve the selected $\mathbb{C} \subset
\mathbb{O}$, and it is measured in the octonionic ambient where the
selection lives. Part C: of the 14 derivations of $\mathbb{O}$, 8 fix the
selected unit and 6 move it; the 8 are the colour algebra, which owes
nothing.

The boson-masses section adds the magnitude: the Higgs is "the dynamical
promotion of that preferred direction, with vacuum value $v$ the magnitude
of the selection", "the geometric factors contain no reference to the
scale", and "the debt is exactly linear in $v$". And it adds the limit: "in
the symmetric phase there is no mediator: every composition stays
division-clean, the norm factorises, nothing settles, and every fermion is
massless".

So the corrected sentence is:

> The associative rungs give spacetime its shape, which is conformal and
> has no size. Size enters when one direction of the non-associative rung
> is selected: the obstruction to moving that selection is the only
> quantity in the construction that is an amount, its magnitude is $v$, and
> every Compton length, hence every ruler and every clock rate, is a pure
> number divided by $v$.

The $S^{7}$ that cannot be a ruler is where the unit lives, but the unit is
not the sphere's non-associativity as such. It is the non-associativity
*made definite by a selection*. Before the selection the octonionic rung
has an associator of uniform magnitude and no preferred direction to
measure it against.

### 13e. What follows: Penrose's universe is the paper's symmetric phase [CANDIDATE]

Three consequences, each only a joining-up of sentences the paper already
has.

1. *The massless universe is already in the paper.* It is the symmetric
   phase of the quoted sentence: no selection, every composition
   division-clean, every fermion massless. The paper draws from this
   "electroweak symmetry breaking, recovered". It does not draw the
   consequence Penrose does: in that phase the construction has its full
   conformal geometry and no size. With the October correction the honest
   form is "no size except the bath's".
2. *Clockwork and register have one origin.* The same passage identifies
   the selection with the question of "why a measurement selects exactly
   one imaginary direction" (`sec:fanout-direction`). A clock needs a
   periodic process and a register. The process runs at a rate set by the
   debt against the selection; the register is the record, which is made
   along the selected direction. If those are one selection, then
   Penrose's "no mass, no clocks" and the framework's "no record, no time"
   are one condition seen from two sides, and section 8's contrast between
   them (clockwork eternal, register finite) is a statement about a
   universe in which the selection persists and its use stops. I had those
   as two independent ingredients; the paper's own identification says
   they are not. This rests on the paper's "One open question, two
   vocabularies", which it flags as deferred, so it is CANDIDATE at best.
3. *The dial and the hand.* The Compton phase lives on $S^{1}$, an
   associative rung, which is why the paper can say "$S^{1}$ contributes
   the time dimension". The associative rung supplies the dial. The debt
   supplies the rate at which the hand moves round it. With no debt the
   dial is there and the hand is still, which is the massless clause of
   the clock paragraph.

### 13f. Where this is weak

- It is an argument about which part of the construction *can* carry a
  unit. It derives no number. The scale $v$ is an input, and so is the
  selection itself.
- "A unit needs a circuit that leaves a remainder" is my gloss on the
  clock paragraph. The remainder of a physical tick is a record; the
  remainder in 13c is an associator. That the second is the first is the
  paper's identification of mass with debt, which the masses section
  states and does not derive.
- The hadronic scale is not obviously covered. The proton's mass is not
  linear in $v$. The paper's line is that the colour sector has "no
  debt-free direction anywhere, hence a gap", and the ledger records that
  no scale in GeV is derived there (`op:qcd-scale`). So "every ruler is a
  pure number divided by $v$" is true of the electron's Compton wavelength
  and unproved for the proton's. The sentence in 13d should be read with
  that exception until `op:qcd-scale` closes.
- Thermal clocks (section 7) exist with no selection at all. The symmetric
  phase is not timeless; it has the bath's time.

Proposed ledger entry, replacing the fourth entry of section 11:

- **CANDIDATE** The associative rungs fix the conformal structure of the
  paper's spacetime and carry no scale; the scale is the magnitude of the
  selection, entering through the associator-debt against it, which is
  linear in the displacement out of the associative subalgebra. The
  symmetric phase is Penrose's massless universe. Exception owed: the
  hadronic scale.

### 13g. Script output (exact)

```
RULER, UNIT, ASSOCIATOR AND SELECTION
seed 20261206, Convention A

Part A  the associative rungs are a protractor
  [PASS] SL(2,C) preserves the interval and commutes with every dilation: it holds no scale  (residuals 2.3e-13, 1.1e-13)
  [PASS] on the sky it acts conformally: angles between directions are preserved  (200 draws, worst change 3.4e-10 rad)
  [PASS] and areas on the sky are not: there is no ruler in it  (local area factor ranges from 0.00146 to 87.1)

Part B  what stops S^7 being a ruler is a length
  [PASS] basis units: the associator has magnitude 0 on 7 triples and 2 on the other 28  (7 zero, 28 of magnitude 2)
  [PASS] inside one quaternion subalgebra a relayed triangle closes exactly  (worst residue 9.1e-16)
  [PASS] outside it the triangle fails to close, and the gap equals the associator  (gap from 0.277 to 1.788; |gap - |[x,y,z]|| < 4.4e-16)
  [PASS] |[u, a, b]| = 2 x (the part of b outside the quaternion subalgebra of u and a)  (500 draws, worst residual 1.8e-15)
   the debt is linear in the displacement out of the ruler subalgebra:
   it is the one quantity in the construction that is a length and not an angle.

Part C  the debt is against the selection, not the rung
  [PASS] derivations of O: 14 in all, 8 of them fix the selected unit  (dim Der = 14, dim of the stabiliser of e_1 = 8, so 6 move it)
   the eight that fix the selection are the colour algebra: natives of the
   non-associative rung that owe nothing.  The paper's register section says the
   same of the gluons, and says the W, quaternionic in its group law, owes because
   it rotates the selection.  So the unit is set by the selection's magnitude, v.

8/8 checks passed
RULER UNIT ASSOCIATOR SELECTION: PASS
```

## 14. The zigzag citation, fixed 2026-12-06T1815 at JS's instruction

- Confirmed by web search: section 25.2 of *The Road to Reality* is "The
  zigzag picture of the electron" and begins on p. 628 (a contents listing);
  a forum post places Fig. 25.2 on p. 631. Not confirmed: the last page,
  632, and the phrase "slightly non-standard" that the quantum-numbers
  section attributes to Penrose. Both stay VERIFY-CITE; the book was not
  opened.
- Zotero: duplicate check over the whole library (0 matches), then one item
  imported as `penrose2004road` into `self-ref-2026-cited` with the
  existing maintainer script (collection 352 to 353 items; key, title,
  author verified through Better BibTeX). Batch:
  `bib/zigzag_citation_fix_refs_2026-12-06T1811.bib`.
- Patch: `scripts/patch_zigzag_citation_road_to_reality_2026-12-06T1815.py`,
  dry run then applied, refuses a second run. It changes
  `\autocite[628--632]{Penrose1994}` to `\autocite[628--632]{penrose2004road}`
  in `quantum_numbers_section_2026-06-08.tex` and
  `interactions_circuits_section_2026-06-08.tex` and adds a VERIFY-CITE
  comment under each. The two `Penrose1994` citations in
  `spacetime_from_non-computability.tex` (the tipped cone) are untouched;
  they are meant for *Shadows of the Mind*, and p. 382 there is unchecked.
- `paper1/references.bib` re-exported by Better BibTeX within a minute; its
  diff is the one new entry. Not built: the build is the Opus session's.
