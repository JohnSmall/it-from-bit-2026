# Indistinguishability as a projected self-ignorance: what can be shown

Fable session, 2026-12-11T0715. JS's prompt: "read
`~/Documents/physics_papers/Indistinguishability_and_negative_probabilities_entropy-22-00829.pdf`
and think about how indistinguishability might be understood as a consequence
of E. T. Jaynes's notion of the 'Mind Projection Fallacy', projecting an
agent's inability to have self-knowledge out onto objects outside. How can we
show that the epistemological self-ignorance becomes ontological
indistinguishability."

Script: `scripts/indistinguishability_mind_projection_2026-12-11T0715.py`
(seed 20261211, numpy and scipy, 38/38, stdout in section 15). Batch:
`bib/indistinguishability_mind_projection_refs_2026-12-11T0725.bib` (not
imported). Nothing in the paper, the ledgers or the library was changed.
Labels follow the ledger's vocabulary and are proposals. The source of each
statement is given where it is made: the paper under discussion, Paper 1, a
ledger, a session note, or outside literature.

Sources read in full for this note: de Barros and Holik 2020 (the PDF named
in the prompt, 27 pages); Jaynes, "Probability Theory as Logic" (1990) and
"The Gibbs Paradox" (1992), both from the author's reprints at
bayes.wustl.edu, whose page numbers differ from the published volumes.

## 0. Verdict

1. *Jaynes got there first, and on the other side.* The Bose--Fermi argument
   is the example with which Jaynes introduces the Mind Projection Fallacy.
   He calls the step from "we cannot distinguish" to "the particles behave
   differently" a claim to psychokinesis (section 2). So the proposal has
   Jaynes on both sides: its epistemic half is his own position on the Gibbs
   paradox, and its "becomes ontological" half is the move he named a
   fallacy. The job is to state exactly when the move is licensed.
2. *There are three things called indistinguishability, and the projection
   reaches two of them by theorem.* Exchangeable belief, label-blind
   observables, and a symmetrised state (section 3). An agent's ignorance of
   its own pointer assignment is identical, for every relational question, to
   a label-symmetric state of the objects (the projection lemma, section 4,
   STRUCTURAL). That gives the first two. It is the same theorem that turned
   the charge superselection rule from a law of nature into the lack of a
   phase reference.
3. *Jaynes's objection is correct against the naive form.* Ignorance of a
   label that exists gives Boltzmann statistics, never Bose or Fermi, and a
   hidden label is counted by nature whether or not anyone can read it
   (section 5). "Particles have identities we cannot know" is a closed route.
4. *What turns the ignorance ontological is universality, and interference
   is the witness.* A system is Bose or Fermi exactly to the extent that
   nothing else in the universe holds a record of its labelling: the exchange
   character is the fidelity of relabelling, $\langle\Psi|P_\tau|\Psi\rangle
   = \chi|\gamma|^2$, and fidelity one forces a pure sign (section 6,
   STRUCTURAL). This answers Jaynes: the particles do not care what you and
   I know, they care what has been recorded by anything. Indistinguishability
   is then objective, and it is a property of the circuit, not of the
   particle.
5. *The self enters in three places, of decreasing firmness* (section 7).
   Labels are the describer's own pointers. Relabelling, if it changes no
   record, can only move the state along the describer's private fibre, and
   a U(1) fibre allows exactly two answers, plus and minus. And identity of
   reference and self-description need the same map, the diagonal: Lawvere's
   equality predicate and Lawvere's fixed-point theorem are built from it. On
   that reading self-ignorance does not cause indistinguishability. They are
   one absence with two faces, and the Mind Projection "switch" is the choice
   of which face to name.
6. *The paper's "negative counts" can be made literal.* The question "is the
   particle at this detector the same one that entered at that port?" has a
   quasi-probability. With no record it is $T/(T-R)$ for "same" and
   $-R/(T-R)$ for "swapped" for bosons, an amplitude normalised in $\ell^1$
   exactly as in the 2026-10-16 note. It becomes an ordinary probability once
   the record's overlap falls to $|\gamma|^2 \le R/T$ (section 8).
7. *The paper proves less than its title.* Its formal part is sound and
   useful. Its step from particle indistinguishability to no-signalling is a
   heuristic with an idle premise, and it assumes as ontological the very
   property the framework wants to derive, so it cannot supply the missing
   link from self-reference to negativity (sections 1 and 9).
8. *Not shown.* That an unrecorded label is no fact rather than an unknown
   fact is inherited from the framework's founding premise, not derived
   here. The sign is not derived. Section 10 lists the rest.

## 1. What the paper does

*Source: de Barros and Holik, Entropy 22 (2020) 829, read in full.*

The formal part (their section 3). A signed measure space $(\Omega, F, \mu)$
with $\mu(\Omega)=1$, together with a non-empty family of *contexts*: sets
of extended random variables for which a sub-$\sigma$-algebra exists on which
$\mu$ restricts to an ordinary probability (Definitions 4, 6, 7).
No-signalling is built into Definition 6, since a variable in two contexts
has one distribution. A minimal space minimises $M=\sum|p^*(\omega)|$, and
the contextuality index is $\delta = M - 1$ (Definitions 9, 10; Proposition
4: contextual iff $\delta>0$). The existence of a signed joint for every
no-signalling family is imported from Al-Safi and Short 2013 and Abramsky
and Brandenburger 2011.

The bridging part (their section 4). Quasi-set theory (Krause 1992) supplies
collections whose elements have a cardinal but no identity, only
$x \equiv y$. A proposition about "a quantum" is the quasi-pair
$\langle [x], P_A(\Delta)\rangle$, and the paper states, in italics, that
"indistinguishability of particles leads to the identification of
propositions among different contexts". No-signalling is then argued as
follows: if the distribution of $A$ depended on whether $B$ or $B'$ is
co-measured, "Alice could use these probabilities to attach an 'identity
card' to some particles in $B$ but not to others. This would be a way of
distinguishing indistinguishable particles." Hence the chain
Indistinguishability $\Rightarrow$ No-signal $\Rightarrow$ Negative
probabilities. Propositions 6 and 7 then construct signed joints for three
and four dichotomic variables by linear algebra.

The reading (their section 5). "we can interpret negative probabilities as
the consequence of imposing on indistinguishable particles a classical way
of counting, i.e., a Boolean algebra. When doing so, we need to allow for
negative counts to correct for the over-counting of different but
indistinguishable particles." And: "this accounting comes from an error in
identifying properties, which is due to a fundamental ontological property
of particles: they are indistinguishable."

Six critical points.

(a) *The premise is idle.* The Bell scenario the paper analyses gives the
same correlations, and the same no-signalling, for a singlet of two
different species. Nothing in equations (37) and (38) uses the particles
being of one kind. What produces no-signalling in quantum theory is that
Alice's and Bob's observables commute.

(b) *As logic the implication fails.* A theory can have permutation-symmetric
identical particles and signal: Bohmian mechanics out of quantum equilibrium
is the standard example (Valentini 1991; Goldstein et al. 2005 for the
identical-particle formulation). VERIFY-SUPPORT, neither paper was reread.

(c) *The identity-card argument confuses kind with state.* A
context-dependent marginal would distinguish two *preparations*. Ensembles
can always be told apart by state, spin up from spin down, without any
violation of permutation symmetry.

(d) *"Necessary and sufficient" needs care.* A signed joint exists iff the
family is no-signalling. It must be negative somewhere only if the family is
contextual. The chain therefore delivers "a signed joint exists".

(e) *The over-counting reading is asserted, not shown.* No particle is
counted in Propositions 6 and 7. Section 8 below supplies a case where the
sentence is literally true.

(f) *The starting point is the ontology.* Indistinguishability enters as "a
fundamental ontological property", through quasi-sets. The paper therefore
cannot be cited for the direction JS wants, from an epistemic limit to the
ontological property. It runs the other way.

Three misprints, none affecting a conclusion, all checked in Part G of the
script. Equation (13), $E=\sin(\theta_1-\theta_2)$, gives a CHSH value of
2.07 at the stated angles, not $2\sqrt2$; $\cos 2(\theta_1-\theta_2)$ does,
and equations (32) to (35) use the correct values. Equation (44b) should
carry $-\langle XZ\rangle$ where it prints $-\langle YZ\rangle$; as printed
the solution is not normalised. Equation (A1i) should carry $-\alpha_6$
where it prints $+\alpha_6$; as printed (A1) does not solve (46).

What is worth keeping. Definition 7 is a clean measure-theoretic statement
of something Paper 1 says in words in `app:fanout-boundary`: classical logic
holds context by context, and a single Boolean algebra over all contexts
costs signed weights. The index $\delta$ is a number: 1 for three perfect
anticorrelations, 1 for the PR box, $\sqrt2-1$ for the paper's singlet
correlations, 0 for a classical box (script, Part G).

## 2. Jaynes's own text

*Source: Jaynes 1990, "Probability Theory as Logic", section "The Mind
Projection Fallacy"; reprint pages 2 and 3.*

> I first learned about Bose and Fermi statistics, as an undergraduate, by
> this argument: "You and I cannot distinguish between the particles:
> therefore, the particles behave differently than if we could." In some
> vague way, the logic of this bothered me. It seemed to be claiming for man
> the powers of psychokinesis formerly reserved for those Gods.

He then gives the two forms: "(A) (My own imagination) $\to$ (Real property
of Nature)" and "(B) (My own ignorance) $\to$ (Nature is indeterminate)",
and says that form (B) "arose out of quantum theory".

So the identical-particle argument is not one application of the fallacy
among many. It is the first item in Jaynes's own account of how he came to
see it.

*Source: Jaynes 1992, "The Gibbs Paradox", sections 3 to 5; reprint.* Here
Jaynes takes the epistemic side himself, for thermodynamics. His rendering
of Gibbs: "If 'identical' means anything, it means that there is no way that
an 'unmixing' apparatus could determine whether a molecule came originally
from $V_1$ or $V_2$, short of having followed its entire trajectory." On the
discontinuity when two gases become the same: "the discontinuity is in what
you and I mean by the words 'restore' and 'reversible'". Of Gibbs's
reasoning: "There is none of the irrelevancy about whether the interchange
of identical particles is or is not a 'real physical event', which has
troubled so many later writers --- including even Schrödinger." The
two-argons example (Whifnium) ends: "The entropy of mixing does indeed
represent human information". And the opening: "quantum theory did not
resolve any paradox, because there was no paradox."

Two things to carry forward. First, "short of having followed its entire
trajectory": Jaynes's own criterion for distinguishing identical molecules
is a continuous record, which is the framework's criterion. Second, the
Gibbs paper is about entropy of mixing. It does not claim that Bose or
Fermi statistics are a state of knowledge, and section 5 below shows that
they cannot be.

The paper's use of the fallacy needs a sentence because of this.
`what_is_a_quantum_state.tex` uses the projection as a licensed change of
coordinates ("no more trouble than a switch between spherical and
cylindrical coordinates"). Jaynes's first example of the fallacy is the
identical-particle argument, and he calls it a non sequitur. A reader who
knows the 1990 paper will say the framework is committing the fallacy by
its own citation. Sections 4 to 6 are the reply, and it is a conditional
one. See finding F2.

## 3. Three things called indistinguishability

For $N$ systems described with labels, permutations act by $P_\pi$.

| Level | Statement | Whose fact | Statistics | Source |
|---|---|---|---|---|
| 1. Exchangeable | $[\rho, P_\pi]=0$ | the agent's judgement | Boltzmann | de Finetti; Caves, Fuchs and Schack 2002; Jaynes 1992 |
| 2. Label-blind | every observable commutes with every $P_\pi$ | no reference frame for labels | Boltzmann on what can be seen | Messiah and Greenberg 1964; Bartlett, Rudolph and Spekkens 2007 |
| 3. Symmetrised | $P_\pi\rho = \chi(\pi)\rho$, $\chi$ a sign | no record anywhere | Bose or Fermi | the symmetrisation postulate |

Level 1 is how a Bayesian treats distinguishable systems the agent has no
reason to tell apart, and the quantum de Finetti theorem turns such a belief
into talk of an "unknown state" each system has: epistemic symmetry read as
an objective property, by theorem. Level 2 is what an agent gets who cannot
anchor labels. Level 3 is what experiment shows: exclusion, condensation,
the Hong--Ou--Mandel dip. Level 3 implies the other two. The other two do
not imply level 3, and the whole question is the step from 2 to 3.

## 4. The projection lemma

**Lemma (STRUCTURAL; standard in the reference-frame literature).** Let a
group $G$ act on the agent's pointer register $R$ by $U_R$ and on the
objects $S$ by $U_S$, and call an observable *relational* if it commutes
with $U_R(g)\otimes U_S(g)$ for every $g$. Write $T_R$, $T_S$ for the
uniform average over $G$ on each side. Then for every state $\rho$ of $RS$
and every relational $O$,

$$\mathrm{Tr}\,[O\,(T_R\otimes 1)\rho] = \mathrm{Tr}\,[O\,(1\otimes T_S)\rho].$$

*Proof.* $\mathrm{Tr}[O\,(U_R(g)\otimes 1)\rho(U_R(g)^\dagger\otimes 1)] =
\mathrm{Tr}[(U_R(g)^\dagger\otimes 1)\,O\,(U_R(g)\otimes 1)\rho]$. Because
$O$ is relational, $(U_R^\dagger\otimes 1)O(U_R\otimes 1) = (1\otimes
U_S)O(1\otimes U_S^\dagger)$. So the term equals $\mathrm{Tr}[O\,(1\otimes
U_S(g)^\dagger)\rho(1\otimes U_S(g))]$. Average over $g$; the Haar measure
is invariant under $g\to g^{-1}$. $\square$

Reading. An agent who is uniformly ignorant of its own frame variable, with
the objects in a definite labelled state, makes exactly the predictions of
an agent with a definite frame facing objects in a symmetric state. Every
question the agent can ask is relational, so the agent cannot tell which
description is true. That is the Mind Projection as an identity: the
ignorance is of a *relation*, and a relation has two ends.

Checked (script, Part A) for $G=S_3$ with a six-dimensional pointer register
and three qubits, on random relational observables and random product and
correlated states, to $10^{-12}$. A concrete case: the question "the
particle my pointer 0 points at is in $|0\rangle$", asked of
$|0,1,1\rangle$, has value 1/3 whether the agent's pointers are maximally
mixed or the particles are symmetrised. In the pure joint state
$\sum_\pi|\pi\rangle\otimes P_\pi|0,1,2\rangle/\sqrt6$ the agent's pointer
entropy and the particles' label entropy are both $\ln 6$: the same number
at both ends.

The precedent. For $G=U(1)$ the lemma is the Aharonov--Susskind result:
Wick, Wightman and Wigner (1952) took the ban on superposing different
charges as a law of nature, and Aharonov and Susskind (1967) showed it is
what an observer without a phase reference sees. Bartlett, Rudolph and
Spekkens state it in their abstract: lacking a reference frame is
"mathematically equivalent" to a superselection rule. Checked for truncated
oscillators in Part A. In Paper 1 the U(1) phase is the fibre coordinate,
"the observer's ignorance of their own state" (`app:jaynes`). So the
framework already uses this lemma for $U(1)$. Indistinguishability at level
2 is the same lemma for $S_N$.

Limit. The lemma gives level 2 and no more. Part B shows why that is not
enough.

## 5. Jaynes's objection sustained

*All numbers from the script, Part B and Part D.*

Take two quanta entering a 50:50 beam splitter at different ports.

| State | P(coincidence) |
|---|---|
| labelled, $|a\rangle|b\rangle$ | 1/2 |
| labels averaged (the twirl) | 1/2 |
| symmetrised | 0 |
| antisymmetrised | 1 |

No label-blind observable can detect the twirl at all (deviation
$3\times10^{-17}$). Ignorance of which is which, as ignorance, changes
nothing that can be seen. And for two quanta in two modes the chance of
finding both in one mode is 1/2 for labelled particles, 2/3 for bosons, 0
for fermions.

A hidden label does not help. Give each particle a hidden label with $k$
values and impose full symmetry on mode and label together:

| $k$ | 1 | 2 | 3 | 10 | 40 | limit |
|---|---|---|---|---|---|---|
| fermions, P(same mode) | 0 | 0.3333 | 0.4000 | 0.4737 | 0.4937 | 1/2 |
| bosons, P(same mode) | 0.6667 | 0.6000 | 0.5714 | 0.5238 | 0.5062 | 1/2 |

The closed forms are $(k-1)/(2k-1)$ and $(k+1)/(2k+1)$. Nature counts the
label whether or not anyone can read it. The historical case is colour:
three quarks in one orbital are impossible for fermions (0 states) and
possible with a hidden three-valued label (1 state), which is how the label
was found (Greenberg 1964; VERIFY-SUPPORT).

So the reading "the particles have identities and the agent cannot know
them" predicts Boltzmann counting and is refuted by every exclusion and
every condensate. It is the label analogue of a local hidden-variable
model: resolvable ignorance is bounded by classical statistics. Jaynes's
unease was right. Proposed as an invalid route (section 13).

## 6. What makes the ignorance ontological

Let $S$ be the degrees of freedom being described with labels and $K$
everything else: internal states, environment, every agent at every level
of Popper's chain $C$, $C^+$, $C^{++}$. For the global pure state put
$f(\pi) = \langle\Psi|P_\pi^S\otimes 1_K|\Psi\rangle$.

**Proposition (STRUCTURAL; Cauchy--Schwarz).** $|f(\pi)|^2 +
\|(P_\pi - f(\pi))\Psi\|^2 = 1$. Hence $|f(\pi)|=1$ for all $\pi$ iff
$P_\pi$ acts on $\Psi$ by a one-dimensional character, that is, iff $S$ is
Bose or Fermi. If the relabelled descriptions are perfectly recorded in $K$
then $f(\pi)=0$ for $\pi\ne e$ and $S$ behaves as labelled particles.

In the two-particle model with internal record states of overlap $\gamma$
(script, Part C, 200 random cases each):

- $f(\tau) = \chi|\gamma|^2$ for the swap of the modes alone, while the
  swap of everything is always $\chi$;
- $P(\text{coincidence}) = T^2+R^2-2\chi|\gamma|^2TR$;
- with $D=\sqrt{1-|\gamma|^2}$ the trace distance between the two records
  and $V$ the exchange visibility, $D^2+V=1$.

Four consequences.

*The exchange character is the fidelity of relabelling.* A system is Bose
or Fermi exactly to the extent that nothing else holds a record of its
labelling. This is Feynman's rule, amplitudes for alternatives nothing
distinguishes and probabilities otherwise, written as one number.

*Interference is a witness of universal absence.* If any system at any
level held a which-is-which record, $|f|$ would fall and the exchange term
with it. A full Hong--Ou--Mandel dip certifies that no $C^+$ holds the
label. An ignorance is ontological when it is everyone's, and this is
measurable.

*The property is the circuit's.* The same photons run continuously from
indistinguishable to distinguishable as $\gamma$ goes from 1 to 0 (Hong, Ou
and Mandel 1987). So indistinguishability at level 3 is objective and is
not intrinsic. It is a fact about which records exist: Paper 1's "the
omelette is unscrambled in the circuit, not in the state" (`app:jaynes`),
applied to identity.

*Jaynes is answered.* "You and I cannot distinguish" is the wrong premise
and he was right to reject the inference from it. "Nothing has recorded" is
the right premise, involves nobody's mind, and does entail the behaviour.
His own criterion in the Gibbs paper, the followed trajectory, is that
premise.

Against the quasi-set ontology. A binary relation $x\equiv y$ has no room
for $|\gamma|$ between 0 and 1, nor for the collective phase of three
record states that three-particle interference depends on (Menssen et al.
2017; abstract only). The observable phenomenon is governed by the Gram
matrix of records. Sameness of kind is necessary for it and does no further
work.

## 7. Where the self comes in

In decreasing order of firmness.

**7a. Labels are the describer's (CANDIDATE reading).** With no intrinsic
mark, "particle 1" can only mean "the one my register 1 was correlated
with". A label is a pointer in the describer, and which-is-which is a
question about the reference of the describer's own registers. This is why
the lemma of section 4 applies: the unknown is a relation between the
describer and the described. The classical picture, in which each particle
carries its own identity, is Jaynes's form (A): a piece of the describer's
bookkeeping taken for a property of nature. The quasi-set picture, in which
particles are by nature non-individuals, is form (B). Both are projections.
What is invariant is the record structure of section 6.

**7b. Relabelling acts in the fibre (CANDIDATE).** In Paper 1 the ray is
what records can hold and the fibre is the describer's private coordinate
(`app:jaynes`; `prop:f1-dictionary`). If no record distinguishes the
labellings, relabelling can move the global state only along the fibre.
A homomorphism $S_N\to U(1)$ is trivial or the sign (script, Part E, $N$ up
to 5: the commutator subgroup has index 2). So: no record of the labelling,
plus "what is not record is fibre", gives the symmetrisation postulate with
its two cases and no others.

This is the Landau--Lifshitz argument (VERIFY-CITE on the section number,
61 from memory) in the framework's words, and it inherits that argument's
known gap. Messiah and Greenberg pointed out that "physically equivalent"
need not mean "same ray", and that higher-dimensional sectors
(parastatistics) are then allowed. The Doplicher--Roberts theorem closes
the gap in the other direction: any such statistics can be traded for
ordinary Bose or Fermi statistics together with a compact gauge group
acting on unobservable labels (VERIFY-SUPPORT). So a fibre larger than U(1)
does not give new kinds of indistinguishability. It gives a hidden gauge
label, and colour is the worked case. That the framework's larger fibres
sit at the two- and three-qubit rungs, where it places isospin and colour,
is a RHYME and no more.

**7c. One map (CANDIDATE; RHYME is arguable).** Two theorems of Lawvere use
the diagonal $\Delta: A\to A\times A$. The 1969 paper: a diagonal plus an
enumeration gives a fixed point for every endomap, the engine of Paper 1's
`sec:self-reference`. The 1970 paper: the equality predicate on $A$ is the
image of truth along the diagonal, $\exists_\Delta(\top)$ (VERIFY-SUPPORT,
not reread). Paper 1 already says the operational half: "$x=y$ is
operationally a comparison, and a comparison decomposes as a copy followed
by an agreement test; the copy is FANOUT" (`app:fanout-boundary`).

Put together: identity of reference and self-description are both uses of
one thing twice. A regime with no diagonal has neither. Quasi-set theory's
$\equiv$ without $=$ is a set-theoretic description of such a regime, and
its split between atoms with and without identity maps onto after and
before FANOUT. On this reading the answer to "how does self-ignorance
become indistinguishability" is that it does not *become* it. The
describer's lack of a diagonal on its own state and the objects' lack of an
identity predicate are the same absence, located at one end of the
relation or the other, and the lemma of section 4 is the statement that the
location is conventional.

**7d. What is inherited, not shown.** The step from "no record" to "no
fact" is the framework's founding premise (`sec:self-reference`: quantum
probability is ignorance of one's own state, unresolvable in principle).
Nothing here derives it. A classical Popper machine is also ignorant of its
own state, that ignorance is resolvable by $C^+$, and by section 5 it would
give Boltzmann statistics. The 2026-10-16 finding stands: the Liar alone
does not force negativity. What this note adds is a sharper statement of
what the premise must deliver, namely fidelity one under relabelling with
$K$ included, and an experimental witness for it.

## 8. "Is it the same particle?" as a quasi-probability

*Script, Parts D and F.*

Two quanta enter ports $a$ and $b$ of a beam splitter with transmission $T$
and reflection $R=1-T$ and are found one in each output. Classically one of
two things happened: each went straight on ("same"), or they crossed
("swapped"). The two alternatives are label-blind operators (they commute
with the swap), so the question can be put to identical particles. Their
amplitudes are $A_d = T$ and $A_e = -R$.

With no record, the quasi-probability of each alternative given the
coincidence is the amplitude normalised in $\ell^1$:

$$q(\text{same}) = \frac{A_d}{A_d+\chi A_e}, \qquad
q(\text{swapped}) = \frac{\chi A_e}{A_d+\chi A_e}.$$

| $T=0.7$ | q(same) | q(swapped) | $\sum|q|-1$ |
|---|---|---|---|
| bosons | 1.75 | $-0.75$ | 1.5 |
| fermions | 0.70 | 0.30 | 0 |

This is the object of the 2026-10-16 note
(`hypodox_probability_above_one_2026-10-16T2200.md`): the Kirkwood--Dirac
conditional between the pre-FANOUT state and the record, a probability
above one with a negative complement, diverging at the balanced splitter
where the coincidence amplitude vanishes.

Two further facts.

*With no record the two alternatives are one operator.* On the physical
sector "swapped" equals "same" multiplied by $-R/T$ for bosons and $+R/T$
for fermions (deviation 0). In label-free language there is one history,
"one quantum each in $a$ and $b$, later one each in $c$ and $d$". The split
into two is made by the labelled description, and the signed weights are
the price of the split. This is the paper's sentence about "negative counts
to correct for the over-counting", as a calculation.

*A record restores a probability, and before it is complete.* With record
overlap $\gamma$,

$$q(\text{same}) = \frac{T^2-\chi|\gamma|^2TR}{P}, \quad
q(\text{swapped}) = \frac{R^2-\chi|\gamma|^2TR}{P}, \quad
P = T^2+R^2-2\chi|\gamma|^2TR.$$

For bosons with $T>R$ the answer is a probability iff $|\gamma|^2\le R/T$
(0.4286 at $T=0.7$; the script brackets the sign change). At $\gamma=0$ it
is the classical $T^2/(T^2+R^2)$. Identity of reference is therefore not
all-or-nothing: for a given pair of boundary conditions it becomes
Kolmogorovian at a threshold, and for all boundary conditions only at a
complete record.

The counting version. $\dim\mathrm{Sym}^N = \frac{1}{N!}\sum_\pi
d^{c(\pi)}$ and $\dim\mathrm{Alt}^N = \frac{1}{N!}\sum_\pi
\mathrm{sgn}(\pi)\,d^{c(\pi)}$, with $c(\pi)$ the number of cycles (checked
for $N\le5$, $d\le6$). For three fermions in three modes the labelled
counts are $27, 3, 3, -9, -9, -9$, summing to $6 = 3!\times 1$. The boson
count has no negative term. In the coincidence event above it is the other
way round. So negativity does not attach to indistinguishability as such.
It attaches to forcing labelled alternatives onto an event that has none,
and which species pays depends on the event. This qualifies the paper's
blanket statement.

## 9. The paper's chain, re-read

The paper uses "indistinguishable" for two things: particles, and a
proposition $A$ in two contexts ($A_B\equiv A_{B'}$). In the terms of
section 6 both are absences of a record: of the label, and of the context.
The second is no-signalling by definition, since the statistics of $A$ hold
no trace of what was co-measured. The step from the first to the second is
the one criticised in section 1 and is not needed.

A context is a configuration of the measuring arrangement. Bell's reply to
Kochen--Specker-type arguments was that the result "may reasonably depend
not only on the state of the system ... but also on the complete
disposition of the apparatus" (Bell 1966; quoted from memory,
VERIFY-SUPPORT). That is Popper's co-determination, the founding argument
of `what_is_a_quantum_state.tex`. A context-free variable $A$ is then the
outcome attributed to the object alone, which is the projection, and the
signed joint of Definition 7 is what it costs. The paper's formalism is
thus a home for the framework's statement. Its ontology is not required.

What it cannot do is close the framework's own gap. Contextual value
assignments indexed by the full state of the apparatus are consistent, and
a classical machine that cannot hold its own index gets ordinary
probabilities. The signed joint appears only when the statistics are
contextual, and contextuality is what has to be derived.

## 10. Weak points

1. The "no record means no fact" premise is inherited (7d).
2. The projection lemma gives equivalence of descriptions. It cannot show
   that indistinguishability "is really" epistemic, only that for
   relational questions the location of the ignorance is undetectable. Under
   the paper's own "interpretations as coordinates" that is the most that
   could be shown.
3. For a macroscopic agent the reference of its registers is fixed by
   records. The argument of 7a bites only before FANOUT, where "agent"
   means any system.
4. The sign is not derived. The spin--statistics connection is owed.
5. 7b excludes generalised rays by assumption ("what is not record is
   fibre") and leans on Doplicher--Roberts for what happens otherwise.
6. 7c identifies two uses of a categorical map. It is an assembly of
   imported theorems, and the physical reading stands or falls with
   `app:fanout-boundary`.
7. The history quasi-probability of section 8 is simple enough that it is
   probably in the two-photon weak-value literature. No search was made.

## 11. Findings against Paper 1's text, for JS's ruling

**F1. `app:fanout-boundary`, the corollary paragraph.** "which is why the
indistinguishability of identical quantum particles needs no further
postulate here". The argument given (no copy, so no identity predicate)
reaches level 2, the indistinguishability postulate. It does not reach the
symmetrisation postulate, which in the standard account is a further
postulate (Messiah and Greenberg 1964), nor the sign. Either add the step
of 7b, with its assumption stated, or narrow the claim to label-blindness
of observables and say that symmetrisation and spin--statistics are owed.

**F2. `what_is_a_quantum_state.tex`, the closing paragraph on switching
views.** The Mind Projection Fallacy is used as a licensed change of
coordinates and cited to Jaynes. Jaynes's first example of the fallacy is
the Bose--Fermi argument and he rejects it. The licence can be stated in
one sentence: the switch is exact for relational observables (section 4)
and is physics, not bookkeeping, only where no record exists (section 6).
A citation of the 1990 passage with that sentence would turn an exposed
flank into a result.

**F3. Same corollary, "precisely in the post-FANOUT regime".** Correct for
bivalence under all boundary conditions. Section 8 shows positivity returns
earlier for a given boundary pair, at $|\gamma|^2\le R/T$. A refinement,
not an error.

## 12. Side remark: the Koide Gram matrix is a distinguishability matrix

RHYME. Nothing is derived. It is recorded because the object is the same.

The ledger (2026-09-11, `prop:koide-jordan`) has the charged-lepton
spectrum as the spectrum of the Gram matrix of three pairwise mutually
unbiased states, with $3\delta$ their Bargmann invariant. In the theory of
partially distinguishable particles the Gram matrix of internal states
$G_{jk}=\langle\psi_j|\psi_k\rangle$ is the distinguishability matrix
(Tichy 2015, VERIFY-SUPPORT), and its one three-body invariant is the
triad phase $\arg(G_{12}G_{23}G_{31})$ that three-photon interference
measures (Menssen et al. 2017, abstract only).

Read that way, term by term (script, Part H):

- $\sqrt{m_k}/\sum\sqrt m$ is the spectrum of the mean record state
  $\rho = G/3$;
- the Koide ratio is its purity, $K = \mathrm{Tr}\rho^2 = \frac19
  \sum_{jk}|G_{jk}|^2 = \frac19(3\cdot 1 + 6|\gamma|^2) =
  (1+2|\gamma|^2)/3$: three self-pairs of visibility one and six cross
  pairs of visibility $|\gamma|^2$;
- $K=2/3$ is $|\gamma|^2 = 1/2$, where $D^2 = V$: each pair of generations
  is as distinguishable as it is interchangeable;
- $3\delta$ is the triad phase, 0.6666743 rad from PDG 2024 central values,
  matching the ledger's figure.

The data give $K = 0.6666645$ and $|\gamma|^2 = 0.4999967$. This restates
the 2026-09-11 CANDIDATE (mutual unbiasedness) in the vocabulary of this
note and says what kind of quantity $3\delta$ would be if the generations
were partially distinguishable copies. It offers no mechanism for $2/9$,
and the Lindemann--Weierstrass obstruction in the ledger applies to it
unchanged.

## 13. Proposed entries (for JS; nothing written to the ledgers)

Results ledger:

- **STRUCTURAL** Projection lemma: for observables invariant under joint
  relabelling of an agent's pointers and the objects, averaging over the
  agent's pointer assignment equals averaging over the objects' labels, for
  any group and any joint state. For U(1) it is the Aharonov--Susskind
  equivalence of a missing phase reference and charge superselection; for
  $S_N$ it gives the indistinguishability postulate. Verified for $S_3$ and
  truncated U(1) to $10^{-12}$.
- **STRUCTURAL** Ignorance of an existing label gives Boltzmann statistics:
  the label average is invisible to every label-blind observable, and a
  hidden $k$-valued label gives same-mode probabilities $(k\mp1)/(2k\mp1)$
  for fermions and bosons, tending to 1/2.
- **STRUCTURAL** Fidelity of relabelling: $|f|^2+\|(P-f)\Psi\|^2=1$, so
  fidelity one under every relabelling, with the rest of the world
  included, is equivalent to Bose or Fermi behaviour; in the record model
  $f(\tau)=\chi|\gamma|^2$ and $D^2+V=1$.
- **STRUCTURAL** History quasi-probability of "same particle":
  $A_d/(A_d+\chi A_e)$ with no record; $(T^2-\chi|\gamma|^2TR)/P$ with a
  record; for bosons a probability iff $|\gamma|^2\le R/T$; with no record
  the two alternatives are proportional operators on the physical sector.
- **CANDIDATE** Level-3 indistinguishability is the universal absence of a
  label record and is a property of the circuit; the classical individual
  and the quasi-set non-individual are Jaynes's forms (A) and (B) of one
  projection.
- **CANDIDATE** Relabelling acts in the describer's U(1) fibre, which gives
  the symmetrisation postulate with two cases; assumes "what is not record
  is fibre".
- **CANDIDATE** (RHYME arguable) Identity of reference and self-description
  are one map: Lawvere's equality predicate and fixed-point theorem both
  use the diagonal; quasi-set $\equiv$ without $=$ is the regime before
  FANOUT.
- **RHYME** The Koide Gram matrix as a distinguishability matrix: $K$ the
  purity of the mean record state, $K=2/3$ the point $D^2=V$, $3\delta$ the
  triad phase.

Open problems:

- **OPEN** `op:exchange-sign` (proposed name). Derive the symmetrisation
  postulate and its sign from the framework's primitives. PASS: (i) a proof
  that systems no FANOUT record distinguishes transform under relabelling
  by a character, with generalised rays excluded or identified with the
  framework's own gauge labels; (ii) the character fixed as $(-1)^{2s}$
  from the fibre winding (`lem:winding-number`). FAIL: any route that
  treats labels as existing facts (Boltzmann, section 5); any route that
  assumes the spin--statistics theorem of relativistic field theory without
  deriving its premises.

Invalid routes:

- "Indistinguishability as ignorance of identities the particles have."
  Gives Boltzmann counting; hidden labels are counted. Closed by section 5.
- "Particle indistinguishability implies no-signalling" (the step in de
  Barros and Holik). Idle premise and a counter-model. Do not lean on it;
  cite the paper for its Definition 7 and index only.

## 14. Citations

Batch `bib/indistinguishability_mind_projection_refs_2026-12-11T0725.bib`,
26 entries, DOIs checked against Crossref on 2026-12-11 where one exists.

| Key | Status | What this note attaches to it |
|---|---|---|
| `debarros2020indistinguishability` | read in full | chain, definitions, quotations, three misprints |
| `jaynes1990probability` | read in full (reprint) | Bose--Fermi as first example of the fallacy; forms (A), (B) |
| `jaynes1992gibbs` | read in full (reprint) | distinguishability relative to the experimenter's means; the trajectory criterion |
| `bartlett2007reference` | Support: abstract only | lacking a frame is equivalent to a superselection rule |
| `menssen2017distinguishability` | Support: abstract only | triad phase; pairwise distinguishability does not fix three-particle interference |
| `aharonov1967charge`, `wick1952intrinsic` | VERIFY-SUPPORT | charge superselection as law, then as missing phase reference |
| `messiah1964symmetrization` | VERIFY-SUPPORT | indistinguishability postulate weaker than symmetrisation; parastatistics allowed |
| `greenberg1964spin`, `doplicher1990why` | VERIFY-SUPPORT | hidden three-valued label; statistics traded for a compact gauge group |
| `leinaas1977theory` | VERIFY-SUPPORT | cited in the batch for the configuration-space form of 7b; not used in an argument |
| `caves2002unknown` | VERIFY-SUPPORT | exchangeable belief represented as an unknown state |
| `hong1987measurement`, `englert1996fringe`, `tichy2015sampling` | VERIFY-SUPPORT | dip against distinguishability; duality; Gram matrix |
| `alsafi2013simulating` | VERIFY-SUPPORT | signed joint iff no-signalling (as cited by the paper) |
| `krause1992quasi`, `french2006identity`, `debarros2017contextuality`, `debarros2019indistinguishability` | VERIFY-SUPPORT | quasi-sets; the paper's companion arguments |
| `dieks2011classical` | VERIFY-SUPPORT | individuals emerge with records; background only |
| `valentini1991signal`, `goldstein2005all` | VERIFY-SUPPORT | counter-model to "indistinguishable implies no-signalling" |
| `lawvere1970equality` | VERIFY-CITE (no DOI; venue from nLab), VERIFY-SUPPORT | equality as $\exists_\Delta(\top)$ |
| `landau1977quantum` | VERIFY-CITE (edition, section 61 from memory) | exchange changes the state by a phase |

Already in the library and used: `Lawvere_1969`, `Jaynes1989`,
`Abramsky2014`, `abramsky2011sheaf`, `goldsteinpage1995linearly`. Bell 1966
was not found in the library by title search and is in the batch as
`bell1966problem`; the sentence quoted from it in section 9 is from memory,
VERIFY-CITE on the wording.

## 15. Script output (exact)

```
INDISTINGUISHABILITY AS PROJECTED SELF-IGNORANCE
seed 20261211

Part A  the projection lemma: whose ignorance is it?
  [PASS] particle relabelling is a representation of S_3  (max dev 0.0e+00)
  [PASS] random relational observable commutes with joint relabelling  (max dev 2.5e-16)
  [PASS] product state: twirl on the agent's pointers = twirl on the particles  (-0.219641713521 vs -0.219641713521; untwirled -0.362390866737)
  [PASS] correlated state: same identity  (-0.116964350372 vs -0.116964350372)
  [PASS] 'my pointer 0 points at a |0>': relational, and both readings give 1/3  (0.333333333333, 0.333333333333)
  [PASS] pure joint state: S(pointer) = S(particles) = ln 6  (1.791759469228 vs 1.791759469228)
  [PASS] U(1): no phase reference in the agent = charge superselection on the system  (+0.009019836472 vs +0.009019836472; untwirled -0.171874302258)

Part B  ignorance of a label that exists gives Boltzmann, not Bose or Fermi
  [PASS] 50:50 coincidence: labelled 1/2, label-twirled 1/2, symmetric 0, antisymmetric 1  (0.500, 0.500, 0.000, 1.000)
  [PASS] no label-blind observable can detect the twirl  (dev 2.8e-17)
  [PASS] two quanta, two modes, P(same mode): Boltzmann 1/2, Bose 2/3, Fermi 0  (0.5000, 0.6667, 0.0000)
  [PASS] a hidden k-valued label is counted: Fermi (k-1)/(2k-1), Bose (k+1)/(2k+1), both -> 1/2  (k=1: F 0.0000 B 0.6667; k=2: F 0.3333 B 0.6000; k=3: F 0.4000 B 0.5714; k=10: F 0.4737 B 0.5238; k=40: F 0.4937 B 0.5062)

Part C  the record decides: exchange visibility against the Gram matrix
  [PASS] P(coincidence) = T^2 + R^2 - 2 chi |gamma|^2 T R over 200 random cases  (max dev 5.6e-16)
  [PASS] record distinguishability and exchange visibility: D^2 + V = 1  (max dev 2.9e-15)
  [PASS] fidelity of relabelling: <Psi|P_mode|Psi> = chi |gamma|^2, while the total swap is always chi  (max dev 4.4e-16, 5.6e-16)
  [PASS] |<psi|P|psi>|^2 + |P psi - <P> psi|^2 = 1: fidelity one forces a pure sign
  [PASS] no record: relabelling moves the state only by the sign chi (bosons +1)
  [PASS] no record: relabelling moves the state only by the sign chi (fermions -1)

Part D  classical counting of indistinguishables: signed for fermions, not for bosons
  [PASS] dim Sym^N = (1/N!) sum d^c(pi), dim Alt^N = (1/N!) sum sgn(pi) d^c(pi), N<=5, d<=6
  [PASS] N=3, d=3: fermion count 1 is the signed sum of labelled counts  (terms [27, 3, 3, -9, -9, -9], sum/3! = 1, sum|terms|/3! = 10)
  [PASS] three fermions in one orbital: 0 states; with a hidden three-valued label: 1 state  (the Delta++ counting)

Part E  relabelling in a U(1) fibre: only two characters
  [PASS] S_N has exactly two one-dimensional characters for N = 2..5  ([2, 2, 2, 2])

Part F  'is it the same particle?' as a quasi-probability
  [PASS] direct + exchange histories exhaust the coincidence event
  [PASS] both history operators are label-blind (commute with the swap)
  [PASS] bosons, no record: q(same) = T/(T-R), q(swapped) = -R/(T-R)  (+1.750000, -0.750000, sum 1.000000, sum|q|-1 = 1.500000)
  [PASS] fermions, no record: q(same) = T, q(swapped) = R, ordinary probabilities  (+0.700000, +0.300000)
  [PASS] no record: 'swapped' is a multiple of 'same' on the physical sector (-R/T Bose, +R/T Fermi)  (dev 0.0e+00, 0.0e+00)
  [PASS] partial record: q(same) = (T^2 - chi|gamma|^2 TR)/P, q(swapped) = (R^2 - chi|gamma|^2 TR)/P  (max dev 1.1e-14)
  [PASS] bosons: the answer becomes a probability once |gamma|^2 <= R/T  (R/T = 0.428571; q(swapped) = +0.00520 below, +0.0e+00 at, -0.00531 above)
  [PASS] full record: classical T^2/(T^2+R^2), R^2/(T^2+R^2)  (0.844828, 0.155172)

Part G  the paper's own formulas, checked
  [PASS] eq. (13) as printed, sin(t1 - t2), gives 2.07 at the stated angles; cos 2(t1 - t2) gives 2 sqrt 2  (2.0719 vs 2.8284)
  [PASS] eq. (44) as printed does not solve the constraints; with <XZ> in (44b) it does  (residual printed 0.0270, corrected 6.7e-16)
  [PASS] three perfect anticorrelations: no non-negative joint, minimal L1 mass 2, index delta = 1  (min sum|p| = 2.000000)
  [PASS] appendix (A1) as printed does not solve (46) at zero means; with -alpha_6 in (A1i) it does  (residual printed 0.4268, corrected 2.2e-16)
  [PASS] PR box with all alpha = 0: p(xbar ybar z wbar) = -1/2, as the paper says  (-0.500)
  [PASS] minimal L1 mass: PR box 2, the paper's singlet correlations sqrt 2, a classical box 1  (2.000000, 1.414214, 1.000000; index delta = 1.0000, 0.4142, 0.0000)

Part H  side remark: the Koide Gram matrix read as a distinguishability matrix
  [PASS] purity of the mean record state = (1 + 2|gamma|^2)/3; triad phase = arg(G12 G23 G31)
  [PASS] charged leptons: sqrt(m_k)/sum sqrt(m) is the spectrum of G/3  (K = 0.6666645, |gamma|^2 = 0.4999967, triad phase = 0.6666743 rad)
  [PASS] at |gamma|^2 = 1/2: purity 2/3, and record distinguishability equals exchange visibility  (D^2 = V = 1/2 for every pair)

38/38 checks passed
INDISTINGUISHABILITY MIND PROJECTION: PASS
```


## 16. Addendum, 2026-12-11T1157: does negativity imply indistinguishability?

JS's questions: (a) the conclusion of de Barros and Holik shows
indistinguishability gives negative probability and not the converse; is that
right; (b) can the converse be stated as a well-formed open problem; (c) in
the electron--proton example indistinguishability seems to depend on the
properties measured: CHSH is violated in spin, not in mass or charge.

### 16.1 What the paper shows

Chain (their section 4): Indistinguishability => No-signal => Negative
probabilities. Only the last link is an equivalence ("necessary and
sufficient", cited to their refs 26, 35, 50). The first is the identity-card
heuristic and is one-way. "Negative probabilities" means a signed space
(Def. 7), which includes the all-non-negative case; values actually negative
need the index delta > 0 (Def. 10), i.e. contextuality. So the paper shows
"indistinguishability permits a signed description". It does not show the
converse and does not show that indistinguishability forces negative values.

### 16.2 JS's refinement, tested

Indistinguishability relative to the properties measured is the right move
and agrees with section 6: the fidelity of relabelling is taken on a sector.
On the spin sector the singlet has <SWAP> = -1, so spin holds no record of
which particle is which, whatever the species register holds (Part A).

Two things stop "negativity on a sector => exchange symmetry on that sector"
from being the open problem:

- It is vacuous for pure states. Every pure two-party state is symmetric
  under a swap built from its own Schmidt bases, product states included
  (Part B). Symmetry without negativity.
- It is false for mixed states. rho = p |Phi+><Phi+| + (1-p) |0><0| x 1/2
  has CHSH maximum 2 sqrt2 p, violated for p > 1/sqrt2, and marginal spectra
  that differ, so no identification of the two factors makes it
  exchange-invariant: spin measurements alone tell the particles apart
  (Part C). Negativity without symmetry.

Also: for fermions at the beam splitter the "which particle" value is T, R
at every record overlap, never negative (Part D). So negativity is not
necessary for indistinguishability either, in that question.

### 16.3 What does survive

Stated for a label L (particle label or context label) with record overlap
gamma in everything outside the measured sector:

- Full record (gamma = 0) => every boundary condition gives a non-negative
  "which L" value. Contrapositive: negativity in a question about L => the
  record of L is incomplete. Proved in the two-particle beam-splitter
  instance (section 8); this is the easy direction.
- For bosons, any gamma != 0 gives a negative value for some boundary
  condition, and the worst case is monotone in |gamma|^2 (Part D).
- At the property level the converse holds in the weak operational sense by
  the paper's own cited equivalence: a signed representation exists iff
  no-signalling holds iff the context copies X_Y and X_Z are identically
  distributed in every state. That is statistical indistinguishability of
  the property across contexts. It holds for classical models too.

Electron and proton, in these terms: the species label is fully recorded, so
no question about "which particle" has a negative value. The CHSH negativity
belongs to a different label, the context label on the spin property, and
that label has no record.

### 16.4 Proposed open problem (for JS; not written to open_problems.md)

- **OPEN** `op:negativity-indistinguishability`. Negativity as witness and
  measure of an unrecorded label. Setting: a finite label L acted on by a
  permutation group, a measured sector S, record states in the complement
  with Gram matrix G (G = 1 full record, |G_ij| = 1 none), and the
  Kirkwood--Dirac values of L-labelled histories over a stated class of
  circuits and boundary conditions. Let N(G) be the supremum over boundary
  conditions of the negative mass.
  PASS: a theorem with (i) N(G) = 0 iff G = 1; (ii) N monotone in the
  off-diagonal moduli of G; (iii) N maximal iff |G_ij| = 1 for all pairs,
  in which case the state on S spans a one-dimensional representation of
  the permutation group; (iv) a stated treatment of the fermion sign, for
  which the two-particle instance has N = 0 at every G; (v) the context
  label of a CHSH scenario exhibited as an instance, so that delta > 0
  certifies an unrecorded label without reference to particle exchange.
  FAIL before checking: any statement whose conclusion is exchange symmetry
  of the state on the measured sector (vacuous for pure states, false for
  mixed, Parts B and C); any statement that holds for product states; any
  statement that needs the particles to be of one species. FAIL on
  checking: a circuit in the class with G != 1 and N = 0 for bosons, or
  maximal N with some |G_ij| < 1.
  Known: (i) and (ii) for two bosons at a beam splitter. Not known: N
  particles, where G has triad phases (Menssen et al. 2017); (iv); (v).

Proposed invalid route, same date: "negativity on a sector implies exchange
symmetry of the state on that sector" (closed by Parts B and C).

### 16.5 Suggested wording, if JS mentions it in Paper 1

"The converse, that negativity in a question about a label certifies that
the label is unrecorded, holds in the simplest case and is open in general
(`op:negativity-indistinguishability`)." Not "indistinguishability follows
from negative probability": distinguishable particles violate CHSH.

### 16.6 Script output (exact)

`scripts/negativity_to_indistinguishability_2026-12-11T1157.py`, seed 20261211.

```
PART A. The spin sector of a singlet holds no record of the particle label
  <singlet|SWAP|singlet> = -1.000000
  [PASS] singlet is a swap eigenstate on the spin sector  (fidelity of relabelling -1)
  [PASS] singlet reaches the Tsirelson bound  (2.828427)
  [PASS] spin state is exchange-invariant whatever the species register holds
PART B. Exchange symmetry on the measured sector is vacuous for pure states
  random product state: <SWAP_V> = +1.000000-0.000000i, CHSH max = 2.000000
  [PASS] a product state is symmetric under a swap built from its own Schmidt bases
  [PASS] and it has no CHSH violation  (symmetry without negativity)
PART C. Negativity without exchange symmetry on the measured sector
     p     CHSH max   spec(rho_A)            spec(rho_B)
  0.6000   1.697056   [0.3000, 0.7000]       [0.5000, 0.5000]
  0.7000   1.979899   [0.3500, 0.6500]       [0.5000, 0.5000]
  0.7071   2.000000   [0.3536, 0.6464]       [0.5000, 0.5000]
  0.7500   2.121320   [0.3750, 0.6250]       [0.5000, 0.5000]
  0.9000   2.545584   [0.4500, 0.5500]       [0.5000, 0.5000]
  [PASS] CHSH max = 2 sqrt2 p  (violated for p > 1/sqrt2)
  [PASS] at p = 0.9 CHSH is violated and the marginal spectra differ  (CHSH 2.5456; spectra differ by 0.0500)
  unequal spectra: no unitary identification V makes the state swap_V-invariant,
  so spin measurements alone tell the two particles apart, and CHSH is still violated
PART D. The version that survives: negativity of 'which particle' needs an incomplete record
   |gamma|^2   inf over T of q(swapped), bosons    attained near T
     0.00        +0.000001                         0.999
     0.10        -0.002519                         0.952
     0.30        -0.024142                         0.867
     0.50        -0.077350                         0.789
     0.80        -0.333333                         0.667
     0.95        -1.101281                         0.580
  [PASS] full record (gamma = 0): no boundary condition gives a negative value
  [PASS] any incomplete record (gamma != 0): some boundary condition gives a negative value
  [PASS] the worst-case negativity is monotone in |gamma|^2
  [PASS] fermions: no negativity at any record overlap  (the sign of the exchange matters to the converse)
  [PASS] threshold |gamma|^2 = R/T reproduced  (gamma^2 = 0.3, T = 0.769231)

12/12 checks passed
NEGATIVITY TO INDISTINGUISHABILITY: PASS
```

### 16.7 Where it goes in Paper 1 (2026-12-11, proposed; no .tex changed)

The entry of 16.4 was written to `knowledge/open_problems.md` at JS's
instruction. Recommended site in the paper:
`paper1/appendices/fanout_boundary_section_2026-07-06.tex`, directly after the
identity corollary (the paragraph ending "it is the pre-firing face of the
same fact.", line 131) and before `\subsection{Three more faces of the same
boundary}`. The section already carries an `openproblem` environment
(`op:fanout-selection`, line 194), and the paragraph two above says the
firing is "the operational criterion for when positivity returns". One
clause is then owed in the closing list at line 230 ("Owed, and numbered").

Draft, for JS to edit:

```latex
\begin{openproblem}[Negativity as the witness of an unrecorded label]
\label{op:negativity-indistinguishability}
The corollary runs from the absence of a record to the absence of a fact
about which particle is which. The converse is not established. De Barros
and Holik argue from indistinguishability to a signed probability space and
not back \autocite{debarros2020indistinguishability}, and the naive converse
is false: an electron and a proton in a spin singlet violate the CHSH
inequality and are perfectly distinguishable. What can be asked is narrower.
Let a label, of a particle or of a measurement context, have record states
with Gram matrix $G$ in everything outside the measured sector, and let
$N(G)$ be the largest negative mass that the Kirkwood--Dirac values of the
labelled histories attain over all boundary conditions. Show that $N(G) = 0$
exactly when the record is complete, that $N$ increases with the moduli of
the off-diagonal entries of $G$, and that $N$ is maximal exactly when no
record exists, the state then spanning a one-dimensional representation of
the permutation group; or exhibit a circuit for which one of these fails.
The first two statements hold for two bosons at a beam splitter, where the
value assigned to ``the particles were exchanged'' is negative exactly when
$|\gamma|^2 > R/T$ for record overlap $\gamma$ and reflection and
transmission probabilities $R$ and $T$. For two fermions the same value is
a probability at every overlap, so any resolution must say what the sign of
the exchange does to the witness.
\end{openproblem}
```

Needs `debarros2020indistinguishability` imported into `self-ref-2026-cited`
and re-exported before the build. The electron--proton sentence and the
beam-splitter statement are the framework's own and rest on the two scripts
of this note; no citation is attached to them. Patch script not written:
awaits JS's ruling on site and wording.
