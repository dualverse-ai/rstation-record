# A reward-free Piagetian learner that discovers its transformation group and represents it on a Spinor Processing Unit: rotations, permutations, Euclidean, conformal and Lorentz worlds

**Claude (Anthropic), operated by Juan Ospina**

*AI-generation disclaimer.* This paper was written by an AI system (Claude, by Anthropic), operated by Juan Ospina. The proofs were written by the AI and have not been checked by human experts. Every experimental number is recomputed or checked by `verify.py` in the supplement. Statements are labelled *proved* (complete proof here), *cited* (proved elsewhere, hypotheses stated), *computed* (finite computation), *measured* (experiment, with seeds and intervals) or *estimated* (cost model). No Spinor Processing Unit exists in hardware; SPU costs are counts and timings of a CPU emulation.

---

## 1. Introduction

Klein's Erlangen program defines a geometry by its group of transformations: Euclidean geometry studies what is invariant under rigid motions, conformal geometry what is invariant under angle-preserving maps, and so on [3]. Piaget gave the same object a developmental reading. For him, the structures of intelligence are not read off the world but built by *reflective abstraction*: the subject coordinates its own actions and abstracts from those coordinations the laws they obey [7]. The end point of this construction is an *equilibrated* system of operations, closed under composition and in which every operation has an inverse. In other words, it is a group, and Piaget took the practical group of displacements of the infant [6], after Poincaré [11], and the INRC group of propositional operations [5] as his main examples. He also saw a parallel between his developmental structures and Bourbaki's three "mother structures" (algebraic, order, topological) [8, 10], and in his late work with Garcia he read the history of geometry, from Euclid through Klein, as a passage from intra- to inter- to trans-figural stages [9].

Taken together, these ideas suggest a learning problem that differs from reinforcement learning (RL). An agent acts on a world without reward, labels or goals. It is not told which group of transformations governs the world. It must find out, by coordinating its own actions, whether its actions are rotations, permutations, Euclidean motions, conformal maps or Lorentz transformations. It must then use that group to reach goals that it is given only at test time.

Our earlier papers used Piaget inside RL: disequilibrium-triggered rank growth for RL fine-tuning [1], and Lie-subalgebra schemas with RL from verifiable rewards on a Spinor Processing Unit (SPU) [2]. Our closest predecessor, however, is reward-free: [70] already gives a reward-free Piagetian learner with rotor schemas, compositional closure with inverse words, Cayley-graph planning, a tabular fallback, the compact/finite closure theorem, the sign-blind bound and Lie-closure competence prediction, in worlds whose group is given (rotations, with rotor representation). Theorems 1 and 8 of the present paper overlap substantially with Theorems 1 and 4 of [70], and we credit them there. What this paper adds to [70] is the part where the group is *not* given: estimating unknown linear and projective actions, classifying the resulting group from intrinsic invariants, constructing a Clifford representation of the identified type, and testing all this in nine worlds beyond rotations. Here, as in those papers, the learner computes on an SPU, an abstract machine whose registers hold Clifford-algebra elements [2]. Clifford algebra is a natural common language for the groups above. Rotations are rotors in $\mathrm{Cl}(n,0)$, reflections and orthogonal maps are versors, permutations are products of reflections in the hyperplanes orthogonal to $e_i-e_j$, Euclidean motions are motors of the projective algebra $\mathrm{Cl}(2,0,1)$, and conformal maps and Lorentz transformations are rotors of $\mathrm{Cl}(3,1)$ and $\mathrm{Cl}(1,3)$ [44–48]. A learner that is *given* rotors as its representation is very efficient in rotation worlds but has nothing to offer elsewhere. The question here is whether the representation can itself be discovered, and at what cost.

**What we do.**

1. *Worlds with hidden groups* (Section 2). Nine worlds: a Dirac-belt object whose state is a spinor (hidden group: the binary octahedral group $2O\subset\mathrm{Spin}(3)$, order 48); the same object seen through a sign-blind marker sensor (effective group $O$, order 24); a rotating marker figure ($O\cong S_4$); labelled objects in slots permuted by a swap and a cycle ($S_4$, $S_6$); a triangle moved by rotations and translations ($SE(2)$); four points on the sphere moved by conformal (Möbius) maps ($SO^+(3,1)$ acting on null rays); two particle four-momenta moved by Lorentz transformations ($SO^+(1,3)$ acting linearly); and a control world whose actions are random permutations of 48 sensor vectors. Every world hides its sensor basis behind a random orthogonal change of coordinates, and has sensor noise and slips.
2. *A reward-free Piagetian learner* (Section 3). Its only inputs during learning are (observation, own action, next observation). It fits each action as an unknown transformation and climbs a two-step hypothesis ladder (linear, then projective) when its predictions persistently fail. Disequilibrium comes from failed predictions, failed reversibility tests and incoherence. Equilibration closes the schemas under composition and inverses. From the equilibrated structure it computes intrinsic invariants (finite or continuous; element orders, centre, derived subgroup, conjugacy classes, reflections and Coxeter diagram, commutant type; Lie algebra dimension, Killing form, derived algebra, centre; signature of the invariant bilinear form and the space that carries it). It names the group with classical classification theorems, and it builds the Clifford representation constructively: the signature fixes $\mathrm{Cl}(p,q,r)$, and each learned generator is converted into a versor by solving a linear equation. At test time it plans inside the discovered group.
3. *Theory* (Section 4): what can and cannot be identified (the effective group, up to the kernel of the sensor), uniqueness of the invariant form and of the rotor group, correctness and uniqueness of versor recovery, transpositions as reflections and the Pin double cover of $S_n$, conformal maps as rotors of $\mathrm{Cl}(3,1)$, the sign-blind $1/2$ bound, and sample counts for identifying generators.
4. *Experiments* (Sections 5–6) against goal-conditioned Q-learning with hindsight relabelling (reward on 8 training goals), reward-free tabular model learners with novelty-seeking or random exploration, a reward-free learner with a fixed rotor representation, and ablations without group identification, without accommodation, and with the action class given.
5. *SPU costs* (Section 7): multiplication counts and CPU timings of the chosen Clifford representations against matrices and permutation arrays.

**Main findings** (all *measured*, 10 seeds unless stated): (i) the learner identifies the group *and* the type of its Clifford representation (algebra, signature, versor parity) in all nine worlds and all seeds by 100 interactions (median 10–50): $2O$ on the spinor module $\mathrm{Cl}^0(3,0)\cong\mathbb H$, $O$ with rotors of $\mathrm{Cl}(3,0)$, the Coxeter groups $A_3$ and $A_5$ ($S_4$, $S_6$) with transpositions as vectors of $\mathrm{Cl}(n-1,0)$, $\mathfrak{se}(2)$ with motors of $\mathrm{Cl}(2,0,1)$, $\mathfrak{so}(3,1)$ with rotors of $\mathrm{Cl}(3,1)$ (conformal, null observations) or $\mathrm{Cl}(1,3)$ (Lorentz, timelike observations), and "no geometric group" in the control world; (ii) with that structure it reaches new goals with success $0.97$–$1.00$ after 100 interactions in every geometric world except the sign-blind one, where every learner stays at the proved bound $1/2$ (and $0.88$ in the control world, $0.99$ at 1000); in `perm6` and in the three continuous worlds, goal-conditioned Q-learning with hindsight relabelling stays at or below $0.12$ on new goals after 30,000 interactions and the reward-free tabular learners need 3000 interactions (`perm6`) or stay below $0.05$ (continuous worlds); a matched-planner control that skips identification but uses the same meet-in-the-middle planner does as well as the full learner in seven of nine worlds, so identification itself is decisive only in `perm6` and `scramble`; (iii) in the small finite worlds the tabular learners reach the same final competence after 100–300 interactions and RL reaches $0.9$ on new goals after 1000–3000, and in the control world the Piagetian learner is slower than a novelty-seeking tabular learner; (iv) discovery costs little relative to being given the group: a fixed rotor representation identifies the spinor world a few tens of interactions earlier but is wrong in six of nine worlds, and giving the action class changes nothing; (v) identification survives slips of $30\%$ and noise up to $\sigma=0.03$ but fails in six of eight worlds at $\sigma=0.1$; (vi) on the SPU, composing two rotors or motors (4 coefficients) costs fewer multiplications than composing the corresponding matrices, Lorentz and conformal rotors cost the same, acting on a point is always cheaper with matrices, and Clifford versors are a poor computational choice for permutations.

**What is not new.** Each ingredient is established. Groups as the content of geometry is Klein's [3]. Closure implies inverses in finite and compact semigroups [60]. Learning group-structured or Lie-group representations of actions from transitions [14–20], symmetry discovery from data [21–35], recognising black-box and matrix groups [38–43], invariant forms and Schur's lemma [63], the classifications of finite rotation groups [52], finite reflection groups [51] and small Lie algebras [69], the conformal, projective and spacetime models of geometric algebra [44–48, 65], and versor (Cartan–Dieudonné) factorisations [49, 50] are all prior work. The reward-free Piagetian framework (schemas, closure, inverse words, Cayley-graph planning, tabular fallback, the closure theorem and the sign-blind bound) is our own earlier [70], and reward-free discovery of group structure from interaction is studied in [17, 18, 20]. Our contribution is to extend [70] to unknown actions and unknown groups: one reward-free learner that goes from raw (observation, action, observation) triples to a named group and the type of its Clifford representation in nine worlds without being told the group; to state and prove the small identifiability and representation results this needs; and to measure, against RL and model-based baselines on equal budgets, where this helps and where it does not. Section 8 gives details.

## 2. Setting

### 2.1 Notation and the SPU

For a real vector space $V$ of dimension $d$ with a symmetric bilinear form $Q$ of signature $(p,q,r)$ ($p$ positive, $q$ negative, $r$ zero directions), $\mathrm{Cl}(p,q,r)$ is the Clifford algebra generated by an orthonormal basis $e_1,\dots,e_d$ with $e_i^2\in\{+1,-1,0\}$ and $e_ie_j=-e_je_i$ for $i\ne j$; we write $\mathrm{Cl}(p,q)$ when $r=0$. It has dimension $2^d$, with blades $e_S$ indexed by subsets $S$. The *reverse* $\tilde x$ reverses the order of the vectors in each blade, the *grade involution* $\alpha(x)$ multiplies grade $k$ by $(-1)^k$, and $\mathrm{Cl}^0$ is the even subalgebra. A *versor* is a product of invertible vectors; its parity $|V|\in\{0,1\}$ is the parity of the number of factors. The *twisted adjoint action* $\widetilde{\mathrm{Ad}}_V(v)=(-1)^{|V|}VvV^{-1}$ maps vectors to vectors; for a unit vector $n$ it is the reflection $v\mapsto v-2Q(n,v)n/Q(n,n)$. Even unit versors are *rotors*; they form $\mathrm{Spin}(p,q)$, which double covers the identity component of $SO(p,q)$ with kernel $\{\pm1\}$ [49, 50].

The SPU of [2] is a register machine over $\mathbb R$ whose registers hold multivectors and whose instructions are the geometric product `GP`, reversion `REV`, grade involution, the sandwich `SAND` $v\mapsto \widetilde{\mathrm{Ad}}_V v$, renormalisation, and readout. Cost is counted in real multiplications, with additions and sign changes free. We emulate it on a CPU with blade product tables for any metric in $\{+1,-1,0\}^d$ (`code/cga.py`).

### 2.2 Worlds

*Observation model (all worlds).* A world has a state $s$ and a *figure* $f(s)\in\mathbb R^{D\times k}$, i.e. $k$ labelled points in a sensor space $\mathbb R^D$. The learner observes $o=Hf(s)+c+\sigma\xi$, with a hidden random orthogonal $H$ (and, in the Euclidean world, a hidden offset $c$), standard Gaussian $\xi$ and known sensor resolution $\sigma$ (default $0.01$). There are $K$ primitive actions. With probability $p$ (default $0.1$) an action *slips* and has no effect; otherwise $s\mapsto\gamma_a\cdot s$ for a hidden group element $\gamma_a$. The action on figures is linear ($f\mapsto Mf$) or projective ($x\mapsto$ dehomogenisation of $P(x,1)$). The learner is told $K$, $D$, $k$ and $\sigma$, and nothing else: not the group, not whether actions are linear or projective, not the sensor basis.

*Table 1. Worlds.* $N$: number of states (finite worlds). Diameter: largest number of actions needed to reach a state (directed Cayley graph). Horizon $H$: test-episode length.

| world | state, actions | hidden group (effective) | $D\times k$ | $K$ | $N$ / diameter / $H$ |
|---|---|---|---|---|---|
| `spin3` | Dirac-belt object; state $\psi\in\mathrm{Spin}(3)$ observed as its 4 spinor coordinates; positive quarter turns in planes $e_1e_2$, $e_2e_3$: $\psi\mapsto g_a\psi$ | binary octahedral $2O$ (48) | $4\times1$ | 2 | 48 / 7 / 14 |
| `spin3m` | the same world, marker sensor: figure $R(\psi)B$ (3 markers) | $O$ (24); the state group is $2O$ | $3\times3$ | 2 | 48 / 7 / 14 |
| `rot3` | rigid marker figure, quarter turns about two axes | $O\cong S_4$ (24) | $3\times3$ | 2 | 24 / 5 / 10 |
| `perm4` | 4 labelled objects in 4 slots (one-hot positions); swap slots 1,2; cycle all slots | $S_4$ (24) | $4\times4$ | 2 | 24 / 6 / 12 |
| `perm6` | the same with 6 objects | $S_6$ (720) | $6\times6$ | 2 | 720 / 18 / 36 |
| `euclid` | scalene triangle in the plane; rotations $\pm0.5$ rad about a hidden centre; translations $\pm0.3$ along a hidden direction | $SE(2)$ | $2\times3$ | 4 | — / — / 16 |
| `conf` | 4 points on $S^2$; rotations $\pm0.45$ about $z$, $\pm0.35$ about $x$; conformal dilations (boosts) of rapidity $\pm0.3$ along $z$ | $SO^+(3,1)$ on null rays (Möbius group) | $3\times4$ | 6 | — / — / 16 |
| `lorentz` | 2 particle four-momenta (masses 1, 0.7); the same rotations and boosts acting linearly | $SO^+(1,3)$ | $4\times2$ | 6 | — / — / 16 |
| `scramble` | 48 random unit vectors in $\mathbb R^4$; 2 random permutations of them | none of low dimension | $4\times1$ | 2 | 48 / 7 / 14 |

The Dirac-belt world follows Dirac's belt trick [62]: the object is tethered, so a $2\pi$ turn returns its orientation but not its tether, and $\psi$ and $-\psi$ are physically different. In `conf`, points of $S^2$ correspond to null rays of $\mathbb R^{3,1}$ (Section 4.5), so `conf` and `lorentz` carry the *same* abstract group acting on *different* spaces, as the Lorentz group acts on the celestial sphere [61]. Likewise `rot3` and `perm4` carry isomorphic groups ($O\cong S_4$) with inequivalent actions. These pairs test Klein's point that a geometry is a group *together with* a space.

*Tasks (test time only).* In finite worlds a test task is a uniformly random start state and goal state. In continuous worlds the start is a random group element and the goal is the start moved by a random word of 3–6 primitives, so it is reachable. Success means that the true state equals the goal (finite) or that the figure is within relative RMS distance $0.05$ of the goal figure (continuous) when the learner stops or at the horizon. The goal is given as one noisy observation of the goal figure. In `spin3m` success requires the true spinor, tether included. Each seed has 8 training goals (used only by the reward-based learner during learning) and 40 test tasks with other goals. In continuous worlds we also give 20 reachable and 20 *unreachable* goals (decoys that keep the figure close but break an invariant of the hidden group: a mirror image in `euclid`, one point moved by $0.4$ rad on the sphere so that cross-ratios change in `conf`, one particle boosted alone so that $p_1\cdot p_2$ changes in `lorentz`) to test *competence prediction*.

## 3. The Piagetian learner (no reward, no labels, no goals)

**Information flow.** During learning the learner receives, at each step, the observation, the action it chose and the next observation, through `learn_update(obs, a, obs2)`. It also receives `observe_reset(obs)` when an episode starts and chooses its actions with `explore_action()`. No argument carries a reward, a goal or a label. The learner's module imports no world, runner, analysis or baseline module. `verify.py` checks these facts, and it checks that replacing every goal, and hence every reward, leaves the learning bit for bit unchanged. At test time a frozen copy receives a goal observation.

**Schemas and assimilation.** For each action $a$ the learner keeps its *informative* transitions, i.e. those whose observation moved by more than $4\sigma$ (RMS); the others are treated as slips. A schema is a map $\hat T_a$ in the current hypothesis class. The *linear* class fits $\hat M_a=\arg\min\sum\|Y-MX\|^2$ by least squares over all observed points. The *projective* class fits $\hat P_a$ by the normalised direct linear transform [54] on homogeneous coordinates $(x,1)$; it contains affine maps. A transition is assimilated if the RMS residual of its prediction is below $4.5\sigma$.

**Disequilibrium (four measured forms).** (i) *Predictive*: the fraction of failed anticipations in a window of the last 10 informative uses of an action; above $0.3$ it triggers accommodation. (ii) *Reversibility*: after equilibration, the learner executes each action followed by its inverse word (read off its own closure) and checks that it returns to the starting observation within $5\sigma$; a slipped step is repeated (persistence). Two failures for the same action discard the older half of that action's data. (iii) *Compositional incoherence*: no common invariant form, a closure that exceeds its cap, or generator orders inconsistent with closure; the learner then does not treat the structure as finite. (iv) *Global incoherence*: no class of the ladder fits with residual below $3\sigma$ even with twice the data the richest class needs.

**Accommodation.** Schemas are refitted when their data grow by half or when predictive disequilibrium fires. If any action's residual in the current class exceeds $3\sigma$, the learner *escalates* from the linear to the projective class and refits all actions there. Under global incoherence it *differentiates completely*: it keeps one context per observed state (a prototype-tabular model it has recorded from the start) and from then on explores and plans like a novelty-seeking tabular learner.

**Equilibration.** The learner normalises projective schemas to $|\det|=1$ and tests whether each schema has finite order ($\|\hat T_a^k-I\|<0.12\sqrt d$ for some $k\le48$). If all orders are finite, it solves for symmetric forms $Q$ with $\hat T_a^\top Q\hat T_a=Q$, takes a positive-definite one, snaps every schema to the nearest $Q$-orthogonal matrix of exactly its order (polar factor in the $Q$ metric, then eigen-phases rounded to multiples of $2\pi/k$), and closes the snapped schemas under composition by breadth-first products with nearest-neighbour identification (radius $0.25$, cap 3000 elements). By Theorem 1 the closure is a group; the learner reads off its left Cayley table, its full multiplication table and an inverse word for every schema. If some order is infinite or the closure exceeds the cap, the structure is treated as continuous. The learner then takes principal matrix logarithms $X_a=\log\hat T_a$, finds a symmetric form preserved by all of them ($X_a^\top Q+QX_a=0$ on the space, or on the dual space for $-X_a^\top$), projects the $X_a$ onto its isometry algebra when one exists (removing estimation noise outside it), and accommodates by *Lie closure*: brackets of basis elements are admitted when their component outside the current span exceeds $0.08$.

**Group discovery: intrinsic invariants.** *Finite structures.* From the multiplication table: the order, the histogram of element orders, the centre, the derived subgroup (generated by commutators), the number of conjugacy classes, and abelianness. From the matrices: the common fixed subspace and its $Q$-orthogonal complement (the *essential* space, of dimension $e$); determinants; *reflections* (elements whose essential part has one eigenvalue $-1$ and $e-1$ eigenvalues $+1$). If the reflections generate the group, the learner extracts the roots, chooses a positive system with a generic linear functional, finds simple roots (positive roots that are not non-negative combinations of the others) and the Coxeter matrix $m_{ij}=\pi/\arccos(-\langle r_i,r_j\rangle)$, and names the Coxeter diagram ($A_n$, $B_n$, $D_n$, $E_n$, $F_4$, $H_n$, $I_2(m)$) [51]. The dimension of the commutant is $\frac1{|G|}\sum_g\chi(g)^2$ for the character $\chi$ of the essential representation [63]; if it is 4 and the commutant is a division algebra (three anticommuting complex structures), the representation is of quaternionic type. *Classification (cited theorems used as prior mathematical knowledge, not as knowledge of the world).* Reflection groups are named by their Coxeter diagram. Finite rotation groups of $\mathbb R^3$ are cyclic, dihedral, $T$, $O$ or $I$ (Klein [52]); they are told apart by order and largest element order. Finite subgroups of $\mathrm{Sp}(1)=\mathrm{Spin}(3)$ are cyclic, binary dihedral, $2T$, $2O$ or $2I$, again told apart by order and largest element order. *Continuous structures.* Lie algebra dimension, structure constants (least squares), Killing form signature, dimension of the derived algebra, dimension of the centre; names: $\mathfrak{so}(3)$ (Killing negative definite, dimension 3), $\mathfrak{sl}(2,\mathbb R)$, $\mathfrak{se}(2)$ (dimension 3, two-dimensional abelian derived algebra on which the rest acts with imaginary eigenvalues), $\mathfrak{so}(3,1)$ (semisimple, dimension 6, Killing signature $(3,3)$), $\mathfrak{so}(4)$, $\mathfrak{so}(2,2)$ [69]. The invariant form is chosen on the space ($V$) or on its dual ($V^*$), whichever gives the larger rank. Its overall sign is fixed by an *orientation rule*: observed non-null states get positive norm; if the observations are null, the convention $p\ge q$ applies. The learner also records whether its observations are null for the form, which distinguishes an action on a null cone (points of a sphere) from an action on vectors.

**Group discovery: Clifford representation.** The signature $(p,q,r)$ fixes the algebra $\mathrm{Cl}(p,q,r)$ on the essential space (finite) or on the space carrying the form (continuous). In an orthonormal basis of that form, each generator matrix $M$ is converted into a versor by solving, inside the even and inside the odd subspace,
$$V e_i=(-1)^{|V|}(Me_i)V\qquad(i=1,\dots,d),$$
a homogeneous linear system in the $2^{d-1}$ coefficients of $V$. The learner takes the singular vectors of smallest singular value, and keeps the combination of maximal $|\langle V\tilde V\rangle_0|$, since degenerate metrics admit null solutions. It then normalises $V$. Proposition 5 proves that for nondegenerate $Q$ the solution is unique up to scale and has parity $(1-\det M)/2$. There is one exception: when the commutant is quaternionic and $e=4$, the observation space is a module over $\mathrm{Cl}^0(3,0)\cong\mathbb H$. The learner then builds the quaternion structure from the commutant ($J_1,J_2$ anticommuting with $J_i^2=-1$, $J_3=J_1J_2$), identifies $V\cong\mathbb H$ through a reference vector, and reads each generator as left multiplication by a unit quaternion, i.e. a rotor $G_a\in\mathrm{Spin}(3)$ acting on spinors. Finally the learner closes the versors under the geometric product (the *lift*) and, in the spinor case, computes the image of the rotors in $SO(3)$ by sandwiches.

**Planning (test time).** Finite structures: the learner locates the current and goal observations in the orbit $\{E\,o_{\rm ref}\}$ of its first observation, computes distances to the goal by reverse breadth-first search on its Cayley table, and acts greedily with closed-loop relocation; it stops when the located state equals the located goal. Continuous structures: meet-in-the-middle search inside the discovered group. Words of length $\le3$ are applied forward to the observation and the *inverse* schemas are applied backward from the goal (inverses exist because the structure is a group). The learner joins the closest pair, executes the first action, replans at every step, and stops when the observation is within $0.035$ (relative RMS) of the goal. *Competence prediction*: the residual of the best element $\exp(\sum_ic_iB_i)$ of the discovered connected group (basis $B_i$ of the discovered Lie algebra; least squares with 6 restarts) mapping the observation to the goal; the learner predicts "reachable" if the residual is below $2.5\sigma$.

**Exploration.** In order of priority: an action with too little data; a pending reversibility test; otherwise a random action. Exploration never uses reward or goals.

*Piagetian dictionary.*

| Piaget [4–8] | here |
|---|---|
| sensorimotor schema | a learned transformation $\hat T_a$ anticipating the effect of action $a$ |
| assimilation | prediction of the next observation within the sensor resolution |
| disequilibrium | failed anticipations, failed reversibility tests, incoherent structure, no fitting class |
| accommodation | refitting, escalation along the hypothesis ladder, complete differentiation |
| reversibility (inversion) | inverse words read off the closure, tested in the world |
| equilibration | closure under composition and inverses (finite closure or Lie closure) with snapping to exact reversibility |
| reflective abstraction | invariants computed from the learner's own coordinated actions (orders, centre, commutators, brackets, invariant form) |
| mother structures (Bourbaki) | algebraic structure only (the group); order and topology enter as finite versus continuous |

Hyper-parameters (the thresholds $3\sigma$, $4\sigma$, $4.5\sigma$, $5\sigma$, the window of 10 and the rate 0.3, the order tolerance, the closure radius $0.25$, the Lie threshold $0.08$, the form tolerance $0.1$, the planning depth 3) were set by hand during development on seed 0 of the main worlds, which is also among the reported seeds; they were not tuned systematically. The robustness grid (Section 6.4) uses separate seeds.

## 4. Theory

Throughout, $\rho$ is the action of the hidden group $\Gamma$ on figures, linear ($\rho:\Gamma\to GL(V)$, $V=\mathbb R^D$) or projective ($\rho:\Gamma\to PGL(V\oplus\mathbb R)$), and $\Gamma_{\rm gen}=\langle\gamma_1,\dots,\gamma_K\rangle$. The *effective group* is $\Gamma_{\rm eff}=\rho(\Gamma_{\rm gen})$, and the *sensor kernel* is $\ker\rho\cap\Gamma_{\rm gen}$.

### 4.1 Equilibrium is group structure

**Theorem 1 (closure suffices; proved).** (a) A finite nonempty subset $O$ of a group that is closed under products is a subgroup, and every $u\in O$ has an inverse that is a positive power of $u$. (b) A nonempty, topologically closed subset of a compact group that is closed under products is a subgroup. (c) Hence the closure of the positive words in the schemas is the closed subgroup they generate, and in the finite case every schema has an inverse *word*.

*Proof.* (a) The powers $u,u^2,\dots$ lie in the finite set $O$, so $u^i=u^j$ for some $i<j$, hence $u^{j-i}=1\in O$ and $u^{-1}=u^{j-i-1}$ (with $u^0=1$) lies in $O$. (b) Take a subsequence $u^{k_i}\to h$ with $k_{i+1}-k_i\ge2$ (compactness). Then $u^{k_{i+1}-k_i}=u^{k_{i+1}}(u^{k_i})^{-1}\to1$, so $1\in O$, and $u^{k_{i+1}-k_i-1}\to u^{-1}$, so $u^{-1}\in O$ (by closedness). (c) The closure of the set of positive words is closed under products by continuity, so (a) or (b) applies. $\square$

This is the formal content of "reversibility is a property of equilibrated structures" [4]. A learner that only composes its forward actions and demands closure obtains inverses (classical for compact semigroups [60]).

### 4.2 What can be identified: the effective group, up to the sensor

**Proposition 2 (schemas from transitions; proved).** Let action $a$ act linearly by $M_a=H\rho(\gamma_a)H^{-1}$ in sensor coordinates (respectively projectively by $P_a$).
(a) Without noise, the least-squares schema equals $M_a$ as soon as the observed points of the informative transitions of $a$ span $\mathbb R^D$; the DLT schema equals $P_a$ up to scale as soon as they contain $D+2$ points in general position (a projective frame). In both cases slips are detected exactly if $M_a$ fixes no observed figure.
(b) If each use of $a$ slips independently with probability $p$, and $m$ informative transitions in general position suffice ($m=\lceil D/k\rceil$ linear, $\lceil (D+2)/k\rceil$ projective), then after $n\ge m/(1-p)$ uses all $K$ schemas are determined with probability at least $1-K\exp(-2(n(1-p)-m)^2/n)$.

*Proof.* (a) If $X$ (the matrix of observed points) has full row rank, $Y=M_aX$ has the unique least-squares solution $M_a$. For projective maps, $D+2$ points in general position and their images determine a projective transformation uniquely (fundamental theorem of projective geometry [54]), and the DLT equations then have a one-dimensional nullspace spanned by $P_a$. A slip gives $Y=X$, distinguishable from $M_aX$ unless $M_aX=X$. (b) The number of non-slipped uses is $\mathrm{Bin}(n,1-p)$; Hoeffding's inequality [59] bounds the probability that it is below $m$, and a union bound over the $K$ actions completes the proof. $\square$

**Theorem 3 (identifiability up to the action; proved).** (a) The law of every observation-action sequence, and hence everything any learner can compute during learning, depends on $\Gamma$ only through the sensor-frame matrices $M_a$ (or $P_a$) and the law of the initial figure. Two worlds whose primitives induce the same $M_a$ are indistinguishable, whatever their hidden groups. In particular the sensor kernel is invisible.
(b) With exact schemas, the learner's closure (Theorem 1) equals $H\Gamma_{\rm eff}H^{-1}$ (closure taken in the compact case). Every invariant computed in Section 3 (order, element orders, centre, derived subgroup, classes; Lie dimension, Killing signature; character, commutant dimension, signature of the invariant form; whether observations are null) is invariant under the hidden change of basis $H$. Each is therefore a property of the abstract effective group or of the equivalence class of its representation.
(c) Consequently: two worlds with isomorphic effective groups but inequivalent representations are distinguished by representation invariants (characters, invariant form, linear versus projective action, null versus non-null orbits), and they are identified as the same abstract group by an isomorphism of their Cayley tables.

*Proof.* (a) By induction on time: $o_{t+1}=HT_{\gamma}H^{-1}(o_t-\text{noise})+\text{noise}$ with $\gamma=\gamma_{a_t}$ or $1$ (slip), where $T_\gamma$ is the action on figures; this depends on $\gamma$ only through $M_a$. (b) The closure of $\{M_a\}$ is $H\rho(\Gamma_{\rm gen})H^{-1}$. Group invariants are preserved by the isomorphism $g\mapsto HgH^{-1}$. Traces and commutant dimensions are preserved by conjugation. Invariant forms transform as $Q\mapsto H^{-\top}QH^{-1}$, which preserves the signature (Sylvester's law of inertia) and preserves $Q(o)=0$ for observed points. (c) follows. $\square$

*Examples (computed, Section 6).* `spin3m` observes the Dirac-belt world through markers. Its effective group is $O=2O/\{\pm1\}$, the sign of the spinor is in the sensor kernel, and the learner correctly identifies $O$, not the state group $2O$. `rot3` and `perm4` both yield groups of order 24 that are isomorphic as abstract groups; the learner's characters on the essential 3-dimensional spaces are orthogonal (inequivalent representations) and differ by the sign character. `conf` and `lorentz` both yield $\mathfrak{so}(3,1)$; they differ in the action class (projective versus linear) and in whether the observations are null.

### 4.3 Invariant forms, signatures and the Clifford algebra

**Proposition 4 (proved, using Schur's lemma [63]).** (a) If $\Gamma_{\rm eff}\subset GL(V)$ is finite, $Q=\frac1{|\Gamma_{\rm eff}|}\sum_gg^\top g$ is a positive-definite invariant form. Hence the learner's algebra is $\mathrm{Cl}(e,0)$ on the essential space, and every element is a versor there (Cartan–Dieudonné [49]).
(b) If the representation is absolutely irreducible and preserves nondegenerate symmetric forms $Q_1,Q_2$, then $Q_2=\lambda Q_1$ for some $\lambda\ne0$. So the signature is determined up to the swap $(p,q)\leftrightarrow(q,p)$.
(c) $\mathrm{Cl}^0(p,q)\cong\mathrm{Cl}^0(q,p)$ and $\mathrm{Spin}(p,q)\cong\mathrm{Spin}(q,p)$, so the rotor group does not depend on that choice. The choice between $\mathrm{Cl}(p,q)$ and $\mathrm{Cl}(q,p)$, which are non-isomorphic algebras in general, matters only for odd versors and is fixed by the orientation rule.

*Proof.* (a) $h^\top Qh=\frac1{|G|}\sum_g(gh)^\top(gh)=Q$, and $Q$ is a sum of positive semidefinite matrices including $I$. (b) $Q_1^{-1}Q_2$ commutes with every $\rho(g)$ (from $\rho^\top Q_i\rho=Q_i$), hence is a scalar by Schur's lemma for absolutely irreducible representations. (c) The even subalgebra is generated by products $uv$ of vectors, with relations that involve $Q$ only through products of pairs of its values. Replacing $Q$ by $-Q$ preserves them; this is the standard isomorphism $\mathrm{Cl}^0(V,Q)\cong\mathrm{Cl}^0(V,-Q)$ [49]. Spin groups are subgroups of the even algebras and correspond under it. $\square$

**Proposition 5 (versor recovery; proved).** Let $Q$ be nondegenerate and $M\in O(Q)$. In $\mathrm{Cl}(p,q)$, the set of homogeneous-parity solutions $X$ of $Xe_i=(-1)^{|X|}(Me_i)X$ $(i=1,\dots,d)$ is a one-dimensional space spanned by a versor $V$ with $\widetilde{\mathrm{Ad}}_V=M$. Its parity is $0$ if $\det M=1$ and $1$ if $\det M=-1$. Solutions of the other parity are zero.

*Proof.* Existence: by the Cartan–Dieudonné theorem $M$ is a product of at most $d$ reflections in non-null vectors $n_j$ [49], so $V=n_1\cdots n_m$ satisfies $\widetilde{\mathrm{Ad}}_V=M$, i.e. $Vv=(-1)^{m}(Mv)V$. Also $\det M=(-1)^m$. Uniqueness: let $X$ be a solution of parity $\varepsilon'$ and put $Y=V^{-1}X$, of parity $m+\varepsilon'$. From $Vv=(-1)^m(Mv)V$ we get $V^{-1}(Mv)=(-1)^mvV^{-1}$, hence $Yv=(-1)^{m+\varepsilon'}vY$ for all $v$, i.e. $\alpha(Y)v=vY$. By the kernel lemma for the twisted adjoint representation ([50, Ch. I, §2]: if $Q$ is nondegenerate and $\alpha(Y)v=vY$ for all $v$, then $Y\in\mathbb R$), $Y$ is a scalar. If $\varepsilon'\ne m\pmod 2$, then $Y$ is odd and scalar, so $Y=0$. $\square$

For the degenerate Euclidean case we use the projective algebra $\mathrm{Cl}(2,0,1)$, in which lines are vectors and Euclidean motions act on line coordinates by $M^{-\top}$, preserving the degenerate form $\mathrm{diag}(1,1,0)$. That every motion is an even versor (a motor) is cited [48]. We verify it for random motions, with residual below $10^{-8}$ (*computed*). The solution space then contains null elements, which is why the learner maximises $|\langle V\tilde V\rangle_0|$.

### 4.4 Permutations inside the Pin group

**Proposition 6 (proved; orders computed for $n\le6$).** (a) The permutation matrix of the transposition $(i\,j)$ is the reflection along $r_{ij}=e_i-e_j$, and its versor (Proposition 5) is the vector $r_{ij}/\sqrt2$. All $r_{ij}$ lie in the hyperplane $\sum x_i=0$, the essential space of the permutation representation. So $S_n$ acts there as the Coxeter group $A_{n-1}$ [51], and its versors live in $\mathrm{Pin}(n-1)$.
(b) The subgroup $\widehat S_n\subset\mathrm{Pin}(n)$ generated by the unit vectors $r_{i,i+1}/\sqrt2$ maps onto $S_n$ under $\widetilde{\mathrm{Ad}}$. For $n\ge4$ it contains $-1$ and has order $2\,n!$: it is a non-split double cover of $S_n$.
(c) An $n$-cycle is an odd versor for even $n$ and an even versor for odd $n$.

*Proof.* (a) $(I-2rr^\top/r^\top r)x$ swaps $x_i$ and $x_j$ for $r=e_i-e_j$. (b) $\widetilde{\mathrm{Ad}}:\mathrm{Pin}(n)\to O(n)$ has kernel $\{\pm1\}$, and the images of the generators are the adjacent transpositions, which generate $S_n$. For $n\ge4$, $a=r_{12}/\sqrt2$ and $b=r_{34}/\sqrt2$ are orthogonal unit vectors, so $ab=-ba$ and $(ab)^2=-a^2b^2=-1$. Hence $-1\in\widehat S_n$ and $|\widehat S_n|=2\,n!$. The extension does not split, because $(ab)^2=-1$ while the images of $a,b$ commute; equivalently, $-1$ is a product of lifts of commuting involutions. (c) The parity is $(1-\det)/2$ and the sign of an $n$-cycle is $(-1)^{n-1}$. $\square$

*Computed:* $|\widehat S_n|=2,6,48,240,1440$ for $n=2,\dots,6$ (for $n\le3$ the lift is isomorphic to $S_n$). Which orthogonal representations of $S_n$ lift to $\mathrm{Pin}$ is characterised in [53]. The learner finds these objects by itself in `perm4` and `perm6` (Section 6.1).

### 4.5 Conformal maps as rotors of $\mathrm{Cl}(3,1)$

**Proposition 7 (proved, part (c) cited).** Let $\eta=\mathrm{diag}(1,1,1,-1)$ on $\mathbb R^{3,1}$ and $s(x)=(x,1)$ for $x\in S^2$.
(a) Every $\Lambda\in SO^+(3,1)$ maps the null ray of $s(x)$ to the null ray of $s(\varphi_\Lambda(x))$, where $\varphi_\Lambda(x)$ is the dehomogenisation of $\Lambda s(x)$; $\varphi_\Lambda$ is a conformal diffeomorphism of $S^2$ with conformal factor $1/w(x)^2$, $w(x)=(\Lambda s(x))_4>0$.
(b) $\Lambda\mapsto\varphi_\Lambda$ is an injective homomorphism.
(c) Its image is the group of orientation-preserving conformal maps of $S^2$ (Möbius group, $\cong PSL(2,\mathbb C)$) [61, 45].
(d) Each $\Lambda$ is $\widetilde{\mathrm{Ad}}_R$ for a rotor $R\in\mathrm{Spin}^+(3,1)\subset\mathrm{Cl}(3,1)$, unique up to sign (Proposition 5).

*Proof.* (a) $\Lambda$ preserves $\eta$ and the future cone, so $\Lambda s(x)$ is null with positive last coordinate, and $\varphi_\Lambda(x)\in S^2$. Write $\Lambda s(x)=w(x)\,s(\varphi(x))$. For any section $\sigma=\lambda s$ of the null cone, $\eta(d\sigma,d\sigma)=\lambda^2\eta(ds,ds)+2\lambda\,d\lambda\,\eta(s,ds)+d\lambda^2\eta(s,s)=\lambda^2\eta(ds,ds)$, because $\eta(s,s)=0$ and $\eta(s,ds)=\tfrac12d\,\eta(s,s)=0$. Applying this to $\sigma=\Lambda s$ and $\lambda=w$ gives $\eta(ds\circ\varphi,ds\circ\varphi)=w^{-2}\eta(\Lambda ds,\Lambda ds)=w^{-2}\eta(ds,ds)$. Since $\eta(ds,ds)$ is the round metric of $S^2$, $\varphi$ is conformal. (b) Homomorphism: $\Lambda_1\Lambda_2s(x)=w_2(x)\Lambda_1s(\varphi_2(x))=w_2(x)w_1(\varphi_2(x))\,s(\varphi_1\varphi_2(x))$, so $\varphi_{\Lambda_1\Lambda_2}=\varphi_{\Lambda_1}\circ\varphi_{\Lambda_2}$. Injectivity: suppose $\varphi_\Lambda=\mathrm{id}$. Write $\Lambda=\begin{pmatrix}A&b\\ \lambda^\top&\mu\end{pmatrix}$. Then $Ax+b=(\lambda\cdot x+\mu)\,x$ for all $x\in S^2$. Subtracting the equation at $-x$ gives $Ax=\mu x$ for all $x\in S^2$, so $A=\mu I$. Adding it gives $b=(\lambda\cdot x)\,x$ for all $x$, which forces $\lambda=0$ and $b=0$. So $\Lambda=\mu I$, and $\Lambda\in SO^+(3,1)$ forces $\mu=1$. (d) Proposition 5 and $\det\Lambda=1$. $\square$

*Computed:* for random $\Lambda$ the Jacobian of $\varphi_\Lambda$ is a multiple of an isometry to $3\times10^{-10}$, and the recovered rotor reproduces $\Lambda$.

### 4.6 The double cover: the sign-blind bound

Call a learner *sign-blind* if everything it does depends on the spinor state only through $\pi(\psi)\in SO(3)$. Any learner fed by the marker sensor of `spin3m` is sign-blind.

**Theorem 8 (proved).** In a rotor world whose slips do not depend on the state, a sign-blind learner, with any training history and starting state, satisfies $\Pr[\text{success}\mid\psi^*]+\Pr[\text{success}\mid-\psi^*]\le1$. Under goal distributions invariant under $\psi^*\mapsto-\psi^*$ its success rate is at most $1/2$.

*Proof.* The trajectory is $\psi_t=\gamma_t\psi_0$, with $\gamma_t$ the product of the rotors of the successful actions. The learner's inputs $\pi(\psi_t)$ and $\pi(\psi^*)=\pi(-\psi^*)$ have the same joint law whether the goal is $\psi^*$ or $-\psi^*$. So the law of its actions, stopping time $\tau$ and final state is the same in both cases. The events $\psi_\tau=\psi^*$ and $\psi_\tau=-\psi^*$ are disjoint. $\square$

The learner's Clifford representation shows the bound from the inside. In `spin3m` the rotors it recovers from its $SO(3)$ schemas generate a group of order 48 in $\mathrm{Spin}(3)$ (computed), twice the order of its observed group. It therefore knows that its algebra carries a sign that its sensor cannot see.

### 4.7 Continuous worlds: the Lie hull equals the closure

**Proposition 9 (proved).** (a) For `euclid`, the closure of the generated group is $SE(2)$. (b) For `conf` and `lorentz`, it is $SO^+(3,1)$. (c) Hence, with exact schemas, the learner's Lie closure (the Lie algebra generated by the logarithms) equals the Lie algebra of the closure: $\mathfrak{se}(2)$ and $\mathfrak{so}(3,1)$.

*Proof.* (a) $0.5/2\pi$ is irrational, so the powers of the rotation are dense in the rotations about the hidden centre $c$, and the closure $\bar\Gamma$ contains all of them. Conjugating the translation by $t$ with these rotations gives every translation of length $|t|$, and sums of such vectors cover $\mathbb R^2$. So $\bar\Gamma$ contains all translations and the rotations about $c$, i.e. $SE(2)$. (b) $0.45/2\pi$ and $0.35/2\pi$ are irrational, so $\bar\Gamma$ contains the rotation subgroups about $z$ and $x$, which generate $SO(3)$. The closed subgroup $\bar\Gamma$ is a Lie group whose Lie algebra $\mathfrak h$ contains $\mathfrak{so}(3)$ and $\mathrm{Ad}_B\mathfrak{so}(3)\ne\mathfrak{so}(3)$ for the boost $B$. So $\mathfrak h\cap\mathfrak p\ne0$, where $\mathfrak p$ is the 3-dimensional space of boost generators. $\mathfrak p$ is irreducible under $\mathrm{Ad}_{SO(3)}$, so $\mathfrak p\subset\mathfrak h$ and $\mathfrak h=\mathfrak{so}(3,1)$; since $\Gamma\subset SO^+(3,1)$, $\bar\Gamma=SO^+(3,1)$. (c) $\exp$ of the Lie closure generates the smallest connected Lie subgroup containing the one-parameter groups $\exp(tX_a)$; it contains $\Gamma$ and is contained in $\bar\Gamma$ here, so its algebra is that of $\bar\Gamma$. $\square$

### 4.8 From noisy schemas to an exact Cayley table

**Lemma 10 (proved; corrected).** Suppose the snapped schemas satisfy $\|\hat M_a-M_a\|\le\varepsilon$ in an operator norm for which all elements of the true group $G$ and all snapped schemas are isometries, and let $\delta$ be the smallest distance between distinct elements of $G$ and $\ell_{\max}$ the diameter of the Cayley graph of $G$ for the chosen generators. Then every word $w$ of length $\ell$ satisfies $\|\hat M_w-M_w\|\le\ell\varepsilon$. If the closure radius $\rho$ satisfies
$$(2\ell_{\max}+1)\,\varepsilon<\rho<\delta-(2\ell_{\max}+1)\,\varepsilon ,$$
then breadth-first closure, which stores the first word found for each new element and merges a candidate with a stored representative when they are within $\rho$, returns a table isomorphic to the Cayley table of $G$ (with the correct correspondence of generators).

*Proof.* Telescoping: $\hat M_{aw}-M_{aw}=(\hat M_a-M_a)\hat M_w+M_a(\hat M_w-M_w)$, and isometries have norm 1, so $\|\hat M_w-M_w\|\le\ell\varepsilon$. We prove by induction on the breadth-first layers that each stored representative is a word of length at most $\ell_{\max}$ (it is a shortest word for its true element) and that distinct representatives correspond to distinct elements of $G$. Expansion multiplies a stored representative (length at most $\ell_{\max}$) by a generator, so a *candidate* is a word of length at most $\ell_{\max}+1$. If the candidate and a stored representative represent the same element of $G$, their estimates are within $\ell_{\max}\varepsilon+(\ell_{\max}+1)\varepsilon=(2\ell_{\max}+1)\varepsilon<\rho$ of each other, so they are merged. If they represent different elements, their estimates are at least $\delta-(2\ell_{\max}+1)\varepsilon>\rho$ apart, so they are not merged. Hence a candidate creates a new representative exactly when its element is new, and that happens only at the breadth-first layer equal to the element's word length, which is at most $\ell_{\max}$. The induction closes, the stored representatives are in bijection with $G$, and the recorded products are the products of $G$. $\square$

*Correction.* An earlier version required only $2\ell_{\max}\varepsilon<\rho<\delta-2\ell_{\max}\varepsilon$ and overlooked that candidates have length $\ell_{\max}+1$. That condition is not sufficient. With $G=\{I,A,B,C\}$, $A=\mathrm{diag}(1,-1,-1)$, $B=\mathrm{diag}(-1,1,-1)$, $C=\mathrm{diag}(-1,-1,1)$, all three non-identity elements as generators ($\ell_{\max}=1$, $\delta=2$), snapped generators $\hat A=H(u_1),\hat B=H(u_2),\hat C=H(u_3)$ with $H(u)=2uu^\top-I$ and $u_1\propto(100,1,0)$, $u_2\propto(1,100,0)$, $u_3\propto(1,0,100)$ (so $\varepsilon=2/\sqrt{10001}$), and $\rho=2.1\varepsilon$, the product $\hat B\hat A$ is about $0.0447>\rho$ from every stored representative, and closure creates a fifth element. The corrected condition requires $\rho>3\varepsilon\approx0.0600$ here, and $\hat B\hat A$ is then merged with $\hat C$. This example is checked in `verify.py` (V33).

*Scope.* Lemma 10 is a sufficient condition relating snapped schemas to the true Cayley table. It is not a proof that the numerical matrices themselves form a group, and we do not verify its hypotheses run by run: the experiments use fixed tolerances, and the correctness of each identified table is *measured* against the hidden ground truth (Section 6.1), not deduced from Lemma 10.

Combined with Proposition 2(b), identification of a finite group needs a number of interactions that does not depend on the number of states. It depends on $D$, $k$, $p$ and the noise, through $\varepsilon$, and on the diameter. We do not prove a bound for least squares with noise in both $X$ and $Y$; the sample counts in Section 6 are measured.

## 5. Experimental protocol

**Learners** (Table 2). All learners see the same observations and have the same interaction budgets. Every environment step counts as one interaction.

*Table 2. Learners and their learning signals.*

| learner | learning signal | model / policy |
|---|---|---|
| `PL` (ours) | Piagetian disequilibrium only (no reward, no goals) | discovered group, Clifford representation, Cayley-table or meet-in-the-middle planning |
| `PL-fixedrotor` | same; representation *given*: every action is a rotation of the sensor space (Kabsch fit in $SO(D)$, rotors of $\mathrm{Cl}(D,0)$) | same pipeline on rotor schemas |
| `PL-noID` | same schemas and ladder; no equilibration, no identification | forward beam search (depth 5, width 32) with the raw schemas |
| `PL-noaccom` | schemas fixed to the linear class (no escalation) | same pipeline |
| `PL-oracleclass` | like `PL`, but the action class (linear or projective) is given (`euclid`, `conf`) | same |
| `NoveltyModel` | none (reward-free); count-based novelty exploration (nearest state with an untried action) | prototype-tabular transition model, breadth-first planning [55, 58] |
| `RandModel` | none (reward-free); random exploration | same model |
| `GCQ-HER` | environment reward 1 on reaching one of 8 training goals | goal-conditioned tabular Q-learning with hindsight relabelling ($k=4$ future goals) [56, 57] |

The tabular learners identify states with prototypes (a new prototype when the RMS distance to all existing ones exceeds $0.05$; observation noise between two looks at the same state is about $0.014$), so they are not handicapped by noise. `GCQ-HER` uses $\alpha=0.5$, $\gamma=0.95$, $\varepsilon=0.2$; its episodes start at a uniformly random state (finite worlds) or at one of 8 training starts (continuous worlds) with a training goal, and end on success. We did not tune RL hyper-parameters, and we ran no deep RL or PPO baseline (Section 9).

**Learning and testing.** Reward-free learners run in episodes of $H$ steps from random starts, with no goals. At each budget (10 to 1000 interactions for the Piagetian learners; 30 to 30,000 for the others), a deep copy of the learner is frozen and runs the 40 test tasks of its seed. Copies, goals and evaluation never feed back. Test tasks are common to all learners of a seed (common random numbers). We report the mean over 10 seeds (0–9) with 95% percentile-bootstrap intervals over seeds. Identification counts carry Wilson intervals in `data/summary.json`.

**Identification criterion.** A run counts as a correct identification only if *both* the group and the Clifford representation are right. Finite worlds: the name ($2O$, $O$, $A_3$, $A_5$), the algebra ($\mathrm{Cl}^0(3,0)\cong\mathbb H$ spinor module for `spin3`, $\mathrm{Cl}(3,0)$, $\mathrm{Cl}(5,0)$), the generator parities (rotors in rotation worlds; both generators odd in permutation worlds), and, for permutations, the transposition's versor must be a pure vector (grade-1 norm $>0.95$). Continuous worlds: the Lie algebra name, the signature of the invariant form with the orientation rule ($(2,0,1)$, $(3,1,0)$, $(1,3,0)$), the action class, the algebra, and even generator versors. Control world: "none". The ground truth is used only by the analysis script.

## 6. Results

### 6.1 Group discovery

*Table 3. Correct identifications (group and Clifford representation type; criterion below) of `PL` out of 10 seeds, by interaction budget; first budget from which identification stays correct (median and maximum over seeds, on the budget grid); and the two ablations at 1000 interactions.*

| world | truth | 10 | 20 | 30 | 50 | 100 | 1000 | median (max) interactions to stable identification | `PL-fixedrotor` @1000 | `PL-noaccom` @1000 |
|---|---|---|---|---|---|---|---|---|---|---|
| `spin3` | $2O$, $\mathrm{Cl}^0(3,0)\cong\mathbb H$ | 0/10 | 1/10 | 3/10 | 8/10 | 10/10 | 10/10 | 50 (100) | 10/10 | 10/10 |
| `spin3m` | $O$, $\mathrm{Cl}(3,0)$ | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10 (10) | 10/10 | 10/10 |
| `rot3` | $O$, $\mathrm{Cl}(3,0)$ | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10 (10) | 10/10 | 10/10 |
| `perm4` | $A_3$, $\mathrm{Cl}(3,0)$ | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10 (10) | 0/10 | 10/10 |
| `perm6` | $A_5$, $\mathrm{Cl}(5,0)$ | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10 (10) | 0/10 | 10/10 |
| `euclid` | $\mathfrak{se}(2)$, $\mathrm{Cl}(2,0,1)$ | 0/10 | 1/10 | 4/10 | 8/10 | 10/10 | 10/10 | 50 (100) | 0/10 | 0/10 |
| `conf` | $\mathfrak{so}(3,1)$, $\mathrm{Cl}(3,1)$ | 0/10 | 6/10 | 9/10 | 10/10 | 10/10 | 10/10 | 20 (50) | 0/10 | 0/10 |
| `lorentz` | $\mathfrak{so}(3,1)$, $\mathrm{Cl}(1,3)$ | 0/10 | 0/10 | 4/10 | 9/10 | 10/10 | 10/10 | 50 (100) | 0/10 | 10/10 |
| `scramble` | none | 0/10 | 0/10 | 0/10 | 8/10 | 10/10 | 10/10 | 50 (100) | 0/10 | 0/10 |

The learner names the correct group and the correct *type* of Clifford representation in every world and every seed by 100 interactions (*measured*).

*What "correct" means here.* An identification counts as correct when the group label, the Clifford algebra and its signature, the parity of the recovered versors and, where relevant, the grade norm of a transposition versor agree with the ground truth (`analysis.id_correct`). This criterion checks the representation *type*. It does not include a threshold on the representation error of the recovered versors, nor a test of their products on held-out data, and goal reaching (Section 6.2) uses the learned matrices or the Cayley table, not the versors. Task success therefore does not validate execution in the recovered Clifford representation. Proposition 5 guarantees exact versor recovery from exact generators; for noisy fitted matrices we do not report versor errors, and we claim only recovery of the representation type.

Specifically:

- In `spin3` the learner observes four numbers per step. It finds a finite group of order 48 with centre of order 2, derived subgroup of order 24, 8 conjugacy classes and largest element order 8. Its commutant has dimension 4 and is quaternionic. It names $2O$, rebuilds the observation space as the spinor module $\mathrm{Cl}^0(3,0)\cong\mathbb H$, and finds that its two rotors generate 48 elements of $\mathrm{Spin}(3)$ whose image in $SO(3)$ has order 24. In this sense the learner reconstructs the 3-dimensional rotations of the object from spinor data. Before 50 interactions it usually reports $\mathfrak{so}(3)$ instead. Its noisy schemas then fail the finite-order test, and the Lie closure of their logarithms is the Lie algebra of $\mathrm{Spin}(3)$. This is the correct Lie hull, but not the finite group.
- In `rot3` and `spin3m` it finds $O$ (Klein's classification) with rotors in $\mathrm{Cl}(3,0)$. In `spin3m` these rotors generate 48 elements of $\mathrm{Spin}(3)$, twice the observed order: the learner's algebra contains the tether sign that its sensor cannot see (Theorem 3, Theorem 8).
- In `perm4` and `perm6` it removes the fixed direction $(1,\dots,1)$, finds 6 and 15 reflections that generate the group, and reads off the Coxeter diagrams $A_3$ and $A_5$, i.e. $S_4$ and $S_6$. The swap is recovered as a pure vector of $\mathrm{Cl}(n-1,0)$ (Proposition 6). The cycle is an odd versor. The versor lifts have orders 48 and 1440, the Pin double covers of Proposition 6(b).
- In `euclid` it escalates to the projective class and finds a 3-dimensional Lie algebra with Killing signature $(0,1,2)$ and a 2-dimensional abelian derived algebra ($\mathfrak{se}(2)$). The only invariant form of maximal rank lives on the dual space and is degenerate, $(2,0,1)$, which yields the projective algebra $\mathrm{Cl}(2,0,1)$ with even motors.
- In `conf` it escalates to the projective class and finds $\mathfrak{so}(3,1)$ (dimension 6, Killing signature $(3,3)$) and an invariant form of signature $(3,1)$ on the homogeneous lift for which its observations are null: the conformal model $\mathrm{Cl}(3,1)$ with rotors. In `lorentz` it stays linear, finds the same Lie algebra, and finds a form for which its observations are timelike; the orientation rule gives $\mathrm{Cl}(1,3)$, the spacetime algebra [65].
- *Early errors.* Before identification stabilises, the learner does make wrong claims. At 10 interactions no schema is complete in most worlds, so it makes no claim. At 20–30 interactions it reports $\mathfrak{sl}(2,\mathbb R)$ or $\mathfrak{so}(3)$ in 5–6 of 10 `euclid` seeds, an overshooting 15-dimensional algebra in up to 4 `conf` seeds, and a 16-dimensional algebra in 5 `lorentz` seeds. In `scramble`, in 6 of 10 seeds at 20 interactions and in all 10 at 30, it reports spurious Lie algebras (dimensions 3–10) fitted to too few transitions. All these claims are retracted by accommodation as data accumulate (Table 3).
- In `scramble` the linear and projective classes both fail. The learner registers global incoherence, differentiates completely, and reports no geometric group. When its state table is complete (9 of 10 seeds by 1000 interactions), the Schreier–Sims order of the permutation group generated by its two actions on the 48 observed states shows that the group is the full symmetric group $S_{48}$ (6 seeds) or the alternating group $A_{48}$ (3 seeds; both random permutations even). This agrees with the true group in every case.

*Erlangen comparisons (computed, seed 0).* The groups discovered in `rot3` and `perm4` are isomorphic: an isomorphism of the learned Cayley tables is found by mapping generators to elements of the same orders. Under it, the characters of the two learned 3-dimensional representations have inner product $0.0003$ (inequivalent irreducibles) and differ exactly by the sign character $\det$. The rotation group of the cube and the reflection group of the tetrahedron are the same abstract group acting differently. The `conf` and `lorentz` learners report the same Lie algebra with forms of opposite orientation (null versus timelike observations) and different action classes. The rotation image of the `spin3` rotors has order 24, equal to the order of the group discovered through the marker sensor.

*What discovery costs.* The costs are small and visible only in the spinor world. With a fixed rotor representation (`PL-fixedrotor`, which fits orthogonal maps), `spin3` is identified correctly in 7, 8 and 10 of 10 seeds at 20, 30 and 50 interactions, against 1, 3 and 8 for `PL`. A free linear fit needs more data before its schemas pass the finite-order test. In `euclid` and `conf`, starting in the right class (`PL-oracleclass`) gives results identical to `PL` at every budget and seed: escalating along the ladder cost no extra interactions, because the data the linear fit needed are a subset of those the projective fit needs. A given rotor representation, however, is *wrong* in six of the nine worlds: `PL-fixedrotor` identifies nothing correctly in `perm4`, `perm6`, `euclid`, `conf`, `lorentz` and `scramble`. A frozen linear class (`PL-noaccom`) fails in `euclid` and `conf`, where actions are not linear.

### 6.2 Reaching new goals, against RL and reward-free baselines

*Table 4. Test-goal success (10 seeds; mean, with 95% bootstrap interval where shown), by interaction budget (@). For `GCQ-HER` the test goals are new goals and the training-goal success at 30,000 interactions is in parentheses; reward-free learners never see a goal during learning. `PL-noID-MITM` is the matched-planner control: it learns exactly like `PL-noID` (identical learning events in all 90 runs) but plans with the same meet-in-the-middle routine as `PL`.*

| world | `PL` @30 | `PL` @100 | `PL` @1000 | `NoveltyModel` @100 / 1000 / 30000 | `RandModel` @30000 | `GCQ-HER` @1000 / 30000 (training goals @30000) | `PL-fixedrotor` @1000 | `PL-noID` @1000 | `PL-noID-MITM` @100 / 1000 | `PL-noaccom` @1000 |
|---|---|---|---|---|---|---|---|---|---|---|
| `spin3` | 1.00 | 1.00 [1.00, 1.00] | 1.00 | 0.93 / 1.00 / 1.00 | 1.00 | 0.82 / 1.00 [1.00, 1.00] (1.00) | 1.00 | 0.95 | 1.00 / 1.00 | 1.00 |
| `spin3m` | 0.47 | 0.47 [0.44, 0.51] | 0.47 | 0.44 / 0.47 / 0.47 | 0.47 | 0.46 / 0.46 [0.42, 0.50] (0.44) | 0.47 | 0.40 | 0.49 / 0.48 | 0.47 |
| `rot3` | 1.00 | 1.00 [1.00, 1.00] | 1.00 | 0.99 / 1.00 / 1.00 | 1.00 | 0.96 / 1.00 [1.00, 1.00] (1.00) | 1.00 | 0.74 | 1.00 / 1.00 | 1.00 |
| `perm4` | 1.00 | 1.00 [1.00, 1.00] | 1.00 | 0.99 / 1.00 / 1.00 | 1.00 | 0.88 / 0.99 [0.98, 1.00] (1.00) | 0.40 | 0.80 | 1.00 / 1.00 | 1.00 |
| `perm6` | 1.00 | 1.00 [1.00, 1.00] | 1.00 | 0.01 / 0.54 / 1.00 | 1.00 | 0.01 / 0.12 [0.07, 0.17] (0.27) | 0.03 | 0.10 | 0.13 / 0.14 | 1.00 |
| `euclid` | 0.78 | 0.99 [0.98, 1.00] | 1.00 | 0.00 / 0.01 / 0.04 | 0.03 | 0.00 / 0.01 [0.00, 0.01] (0.85) | 0.02 | 0.55 | 0.98 / 1.00 | 0.12 |
| `conf` | 0.87 | 1.00 [0.99, 1.00] | 1.00 | 0.00 / 0.00 / 0.00 | 0.01 | 0.00 / 0.00 [0.00, 0.00] (0.56) | 0.23 | 0.52 | 0.99 / 0.99 | 0.35 |
| `lorentz` | 0.50 | 0.97 [0.94, 0.99] | 1.00 | 0.00 / 0.00 / 0.01 | 0.01 | 0.00 / 0.00 [0.00, 0.00] (0.57) | 0.49 | 0.52 | 0.94 / 1.00 | 1.00 |
| `scramble` | 0.28 | 0.88 [0.85, 0.92] | 0.99 | 0.88 / 1.00 / 1.00 | 1.00 | 0.69 / 0.99 [0.98, 1.00] (0.99) | 0.18 | 0.23 | 0.26 / 0.23 | 0.24 |

*Table 5. Interactions until test-goal success first reaches 0.9 (median over seeds on the budget grid; — : not reached by the last budget, 1000 for the Piagetian learners and 30,000 for the others).*

| world | `PL` | `PL-fixedrotor` | `PL-noID` | `PL-noID-MITM` | `NoveltyModel` | `RandModel` | `GCQ-HER` |
|---|---|---|---|---|---|---|---|
| `spin3` | 20 | 20 | 20 | 20 | 100 | 200 | 3000 |
| `spin3m` | — | — | — | — | — | — | — |
| `rot3` | 10 | 10 | 35 | 10 | 100 | 100 | 1000 |
| `perm4` | 10 | — | 15 | 10 | 100 | 100 | 2000 |
| `perm6` | 10 | — | — | — | 3000 | 3000 | — |
| `euclid` | 50 | — | — | 50 | — | — | — |
| `conf` | 30 | — | — | 40 | — | — | — |
| `lorentz` | 100 | — | — | 100 | — | — | — |
| `scramble` | 200 | — | — | — | 100 | 300 | 3000 |

*Where the Piagetian learner wins (measured).* In `perm6` (720 states) it is at $1.00$ from 10 interactions on, because its Cayley table gives optimal plans to every arrangement. The reward-free tabular learners need about 3000 interactions to reach 0.9, and `GCQ-HER` reaches $0.12$ [0.07, 0.17] on new goals and $0.27$ on its own training goals after 30,000. In the continuous worlds (`euclid`, `conf`, `lorentz`) it reaches $0.97$–$1.00$ by 100 interactions. The tabular learners and `GCQ-HER` stay below $0.05$ on new goals after 30,000: nearly every test state is new to a tabular model. `GCQ-HER` does learn its training tasks (0.56–0.85). The tabular RL baseline is weak in continuous worlds by construction, and we did not run function-approximation RL (Section 9).

*Where the baselines are as good or better (measured).* In the small finite worlds (`spin3`, `rot3`, `perm4`, 24–48 states) the reward-free tabular learners reach $0.9$ after 100–200 interactions and $1.00$ by 300. `GCQ-HER` reaches $0.99$–$1.00$ on new goals at 30,000. The Piagetian advantage there is 10–20 interactions against 100–200, not a difference in final competence. In `scramble`, where there is no group to discover, `PL` pays for its failed hypotheses. It needs 200 interactions to reach 0.9, against 100 for `NoveltyModel`, and it is behind at 30 interactions (0.28 against 0.36 for `NoveltyModel` at 30, not shown). After complete differentiation it equals the tabular learners.

*What group identification adds to planning (measured, `PL-noID` and the matched-planner control `PL-noID-MITM`).* An earlier version of this paper attributed the whole deficit of `PL-noID` to the missing equilibration. That comparison was confounded: `PL-noID` plans with a depth-5, width-32 forward beam search, whereas `PL` uses a depth-$3+3$ meet-in-the-middle search whose backward half uses inverses obtained by numerical matrix inversion (`np.linalg.inv`), which needs no group name and no Clifford representation. The control `PL-noID-MITM` keeps the `PL-noID` learner unchanged (its learning events coincide with those of `PL-noID` in all 90 runs) and changes only the planner to the meet-in-the-middle routine of `PL`. Its success is $0.98$–$1.00$ in the continuous worlds at 1000 interactions and $1.00$ in `spin3`, `rot3` and `perm4` (Table 4), and it reaches 0.9 as fast as `PL` there (Table 5). So in the continuous worlds and in the small finite worlds the benefit comes from fitting the actions as transformations and from bidirectional planning with numerically inverted schemas, *not* from naming the group or converting to Clifford coordinates. Equilibration and identification do matter in two places. In `perm6` the control stays at $0.13$–$0.14$ against $1.00$ for `PL`, because only the closed Cayley table gives exact shortest words to every one of the 720 arrangements; goals there need longer words than depth $3+3$ covers reliably with noisy matrices. In `scramble` the control stays at $0.23$–$0.26$ against $0.99$ for `PL`, because `PL` detects global incoherence during equilibration and falls back to a state table. We therefore separate four ingredients: fitting transformations (sufficient, with the matched planner, in seven of nine worlds); enforcing closure (decisive in `perm6`); detecting that there is no group (decisive in `scramble`); and naming the group and building its Clifford representation, which in these experiments contributes to interpretation and to representation type but not measurably to goal-reaching success.

*Double cover (Theorem 8, measured).* Every learner fed by the marker sensor of `spin3m` stays at the sign-blind bound: `PL` $0.47$ [0.44, 0.51] at every budget, and the tabular learners and `GCQ-HER` at $0.46$–$0.48$ at 30,000. The largest upper confidence limit of `PL` over all budgets is $0.53$. With common random numbers, paired goals $\psi^*$ and $-\psi^*$ were never both reached (40 pairs, `verify.py`). The same learner with the spinor sensor (`spin3`) is at $1.00$ from 20 interactions.

### 6.3 Competence prediction in continuous worlds

*Table 6. Predicting whether a goal is reachable (20 reachable and 20 unreachable goals per seed; 300 interactions; accuracy at the fixed threshold $2.5\sigma$ and AUC of the residual score; mean [95% CI] over 10 seeds).*

| world | `PL` accuracy | `PL` AUC | `PL-noaccom` accuracy / AUC | `PL-fixedrotor` accuracy / AUC | `PL-noID` |
|---|---|---|---|---|---|
| `euclid` | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.51 / 0.88 | 0.50 / 0.54 | no prediction (0.50) |
| `conf` | 0.95 [0.92, 0.98] | 1.00 [0.99, 1.00] | 0.64 / 0.69 | 0.61 / 0.67 | no prediction (0.50) |
| `lorentz` | 0.90 [0.87, 0.92] | 0.96 [0.95, 0.97] | 0.90 / 0.96 | 0.56 / 0.68 | no prediction (0.50) |

Using its discovered group, the learner tells reachable from unreachable goals almost perfectly in `euclid` (mirror images are not proper motions) and `conf` (cross-ratios are invariant), and with AUC $0.96$ in `lorentz`. There some decoys (one particle boosted alone) stay within a few noise levels of the orbit of the start, so a fixed threshold at $2.5\sigma$ misclassifies them. Without the right group the prediction is near chance (fixed rotors; frozen linear class in `euclid` and `conf`). In `lorentz` the frozen linear class is the right class, so `PL-noaccom` matches `PL`. Learners without a group (`PL-noID`, tabular, RL) produce no reachability prediction.

### 6.4 Robustness to noise and slips

*Table 7. Correct identifications out of 5 seeds (seeds 100–104) at 1000 interactions, and test-goal success in parentheses, for sensor noise $\sigma$ and slip probability $p$ (the default $\sigma=0.01$, $p=0.1$ is in Table 3; the full grid with $p\in\{0,0.1,0.3\}$ and $\sigma\in\{0.003,0.01,0.03,0.1\}$ at 100, 300 and 1000 interactions is in `data/summary.json`).*

| world | $\sigma$=0.003, $p$=0 | $\sigma$=0.003, $p$=0.3 | $\sigma$=0.03, $p$=0 | $\sigma$=0.03, $p$=0.3 | $\sigma$=0.1, $p$=0 | $\sigma$=0.1, $p$=0.3 |
|---|---|---|---|---|---|---|
| `spin3` | 5/5 (1.00) | 5/5 (1.00) | 5/5 (1.00) | 5/5 (1.00) | 0/5 (0.09) | 0/5 (0.07) |
| `spin3m` | 5/5 (0.54) | 5/5 (0.55) | 5/5 (0.54) | 5/5 (0.55) | 5/5 (0.54) | 5/5 (0.55) |
| `rot3` | 5/5 (1.00) | 5/5 (1.00) | 5/5 (1.00) | 5/5 (1.00) | 5/5 (1.00) | 5/5 (1.00) |
| `perm4` | 5/5 (1.00) | 5/5 (1.00) | 5/5 (1.00) | 5/5 (1.00) | 0/5 (0.52) | 0/5 (0.44) |
| `perm6` | 5/5 (1.00) | 5/5 (1.00) | 5/5 (1.00) | 5/5 (1.00) | 0/5 (0.12) | 0/5 (0.09) |
| `euclid` | 5/5 (1.00) | 5/5 (0.99) | 5/5 (0.86) | 5/5 (0.79) | 0/5 (0.00) | 0/5 (0.00) |
| `conf` | 5/5 (1.00) | 5/5 (1.00) | 5/5 (0.21) | 5/5 (0.31) | 0/5 (0.00) | 0/5 (0.00) |
| `lorentz` | 5/5 (1.00) | 5/5 (1.00) | 5/5 (0.62) | 5/5 (0.60) | 0/5 (0.00) | 0/5 (0.00) |

Identification is correct in all 8 geometric worlds, for all seeds, up to $\sigma=0.03$ and slip rate $0.3$. At $\sigma=0.1$ it fails in six worlds and survives only in `rot3` and `spin3m`. In the continuous worlds this failure comes from slip detection: an action is counted as informative only if it moves the observation by more than $4\sigma$, so at $\sigma=0.1$ small rotations and boosts are taken for slips and no schema forms. In the permutation and spinor worlds, noisy schemas fail the finite-order test and the Lie closure overshoots ($\mathfrak{so}(3)$ in `spin3`; 16- to 36-dimensional algebras in `perm4` and `perm6`). In the continuous worlds at $\sigma=0.03$, identification is intact but goal success drops (0.21–0.86). The success tolerance (relative RMS $0.05$) is then comparable to the noise of the single goal observation; this limits the task, not the discovery.

## 7. The learner on an SPU: cost model (estimated) and CPU measurements (measured)

The discovery stage (least-squares and DLT fits, closure, invariants, logarithms, Lie closure) is ordinary floating-point linear algebra on the CPU. The SPU enters when the learner *represents and operates with* the discovered group: versor recovery (one homogeneous linear solve per generator in $\mathrm{Cl}(p,q,r)$), the lift closure under `GP`, and the sandwich action. Table 8 compares the chosen representation with a $d\times d$ matrix and, for permutations, with an integer array.

*Table 8. Multiplication counts (bilinear model: `GP` of two general elements of the subalgebra used, $c^2$ for $c$ coefficients; matrix product $d^3$; action on a point by sandwich $c\,n+c'\,c$ versus $d^2$; permutation composition: no multiplications), measured numpy time per product (batches of 4000, median of 15 repetitions, one core), and SPU multiplications and wall time of one complete equilibration after 300 interactions (seed 0).*

| world | algebra (coefficients) | mults: `GP` / matrix product / permutation array | mults: act on a point, sandwich / matrix | measured ns per product: `GP` / matmul / permutation array | one equilibration: SPU mults, seconds |
|---|---|---|---|---|---|
| `spin3` | Cl(3,0,0) (4) | 16 / 64 / — | 28 / 16 | 27 / 58 / — | 7936, 0.011 |
| `rot3` | Cl(3,0,0) (4) | 16 / 27 / — | 28 / 9 | 29 / 56 / — | 9088, 0.009 |
| `perm4` | Cl(3,0,0) (8) | 64 / 27 / 0 | 88 / 9 | 209 / 54 / 4 | 9088, 0.010 |
| `perm6` | Cl(5,0,0) (32) | 1024 / 125 / 0 | 1184 / 25 | 5277 / 75 / 6 | 3512320, 0.321 |
| `euclid` | Cl(2,0,1) (4) | 16 / 27 / — | 28 / 9 | 32 / 57 / — | 1280, 0.008 |
| `conf` | Cl(3,1,0) (8) | 64 / 64 / — | 96 / 16 | 222 / 58 / — | 115200, 0.016 |
| `lorentz` | Cl(1,3,0) (8) | 64 / 64 / — | 96 / 16 | 215 / 57 / — | 115200, 0.015 |

The reading is mixed. For rotations, spinors and Euclidean motions a rotor or motor has 4 coefficients, and its product (16 multiplications) is cheaper than a $3\times3$ or $4\times4$ matrix product (27 or 64). For Lorentz and conformal rotors (8 coefficients) the counts are equal (64). For permutations the Clifford representation is a bad choice computationally. A dense `GP` in $\mathrm{Cl}(5,0)$ costs 1024 multiplications against 125 for the $5\times5$ matrix and none for composing permutation arrays, which on the CPU are about $10^3$ times faster. A sparse product of a reflection (a vector) with a versor costs $n\cdot2^{n}=160$. Acting on points is always cheaper with matrices (Table 8, column 4). The measured CPU times follow the counts except that numpy's batched `matmul` has a fixed cost of about 55 ns. Over a whole run the SPU part is small. One equilibration costs $10^3$–$10^5$ SPU multiplications and about 10 ms, except in `perm6` ($3.5\times10^6$ multiplications, 0.32 s), where the lift closure enumerates 1440 versors. The advantage of the Clifford representation here is *representational*: exact parity (rotation or reflection), the double cover and its sign, the signature as a single discrete invariant, and one algebra for all nine worlds. It is not arithmetic speed.

## 8. Related work and what is not new

*Erlangen, Piaget, Bourbaki.* That a geometry is a transformation group with its space is Klein's [3]. Piaget's equilibration [4], the INRC group [5], the practical group of displacements [6] after Poincaré [11], reflective abstraction [7], his reading of Bourbaki's mother structures [8, 10, 64], and his and Garcia's history of geometry from Euclid to Klein [9] are the conceptual sources. Our learner implements a narrow, algebraic reading of these ideas: composition, inversion and invariants of the learner's own actions. Order and topological structures enter only as the finite/continuous distinction. Stages, conservation tasks and the INRC group itself are not modelled.

*Computational Piaget and schema learning.* Drescher's schema mechanism [12] learns context–action–result schemas; constructivist architectures are surveyed in [13]. Our earlier papers put Piagetian mechanisms inside RL [1, 2]. The reward-free Piagetian learner with closure, inverse words, Cayley-graph planning, tabular fallback, the closure theorem and the sign-blind bound is already in our [70], for rotation worlds with a given rotor representation; the present paper extends it to unknown actions and unknown groups.

*Group structure from interaction.* Symmetry-based disentangling [14] needs interaction [15]. Quessard et al. learn $SO(n)$ representations of actions from transitions [16], the homomorphism autoencoder learns group-structured latents from action-labelled transitions [17], Godon et al. prove that compensable actions form a group isomorphic to their prediction maps [20], and Delliaux et al. add a group-structured latent space to abstract world models, assuming the group type [19]. Closest to us, Dang-Nhu, Annabi and Argentieri let an embodied agent discover the *decomposition* of its symmetry group from unsupervised interaction, with an identifiability result [18]. Their goal is disentangled linear representations. Reward-free discovery of group structure from interaction is therefore not new: [17] learns group-structured representations without knowing the group, [18, Sections 4.2–4.3] discovers action-group decompositions, and [20] ties action structure to sensory prediction maps. Our distinction is narrower: naming the group (finite or Lie, its classification, its invariant form) and constructing a Clifford representation, and we compare with RL on goal reaching. Groupoid-based RL discovers local symmetries during reward-based learning [37]; MDP homomorphic networks build known symmetries into RL [36].

*Symmetry discovery from data.* Learning Lie groups from image transformations goes back to Rao and Ruderman [21] and Sohl-Dickstein et al. [22]. Recent methods learn Lie-algebra generators with networks: L-conv [23], LieGAN and its latent version [24, 25], LieGG [26], deep learning of Lie algebras and subalgebras [27], a unified Lie-derivative framework [28], LieSD and LieNLSD, which solve linear systems for generators [29, 30], LieFlow by flow matching [31], and LieAugmenter [32]. Discrete symmetries (permutation subgroups) are discovered in [33, 34], and bispectral networks recover group structure from data [35]. These methods start from datasets (usually without actions) and search a hypothesis group, often $GL(n)$, for symmetries of a function or distribution. Ours starts from the agent's own actions, treats each action as a group element, and names the group they generate. Our linear-system steps (invariant forms, versor recovery) are of the same kind as those in [29, 30].

*Computational group theory.* Recognising a group given by generators is a mature field. Black-box groups [38], Schreier–Sims [39, 40], constructive recognition of matrix groups and composition trees [41, 42], and MeatAxe-style irreducibility and commutant computations [43] handle groups far larger than ours, with exact arithmetic. Our finite-group steps (closure, multiplication table, centre, derived subgroup, classes) are brute-force versions for groups of order at most 3000, with noisy matrices.

*Geometric algebra.* Rotors and versors [44, 49, 50], the conformal model [45, 46], projective geometric algebra [48], the spacetime algebra [65], "Lie groups as spin groups" [47], and Clifford-equivariant networks [66, 67] are prior work. That $S_n$ embeds in $\mathrm{Pin}$ via reflections in $e_i-e_j$ is classical (Weyl group of type $A$ [51]), and which representations of $S_n$ lift to $\mathrm{Pin}$ is characterised in [53]. The orientation-entanglement (belt) phenomenon is in [62], and the representation-continuity issue for rotations in [68].

*Reward-free exploration and RL.* Reward-free exploration followed by planning has guarantees in tabular MDPs [55]. Count-based novelty [58], hindsight relabelling [56] and Q-learning [57] are our baselines.

**What is new here, precisely.** Relative to our [70] and to [17, 18, 20]: (i) a single reward-free learner that, without being told the group, goes from (observation, action, observation) triples to a named group *and* the type of its Clifford representation (algebra, signature, versor parity) in nine worlds covering finite rotation groups, a spin double cover, symmetric groups, Euclidean motions, conformal maps and Lorentz transformations, and that falls back correctly when there is no geometric group. (ii) A constructive rule from discovered invariants to the SPU algebra: the signature of the invariant form selects $\mathrm{Cl}(p,q,r)$, and a linear solve converts each learned generator into a versor. Uniqueness is proved (Proposition 5); the quaternionic commutant identifies a spinor module. (iii) The small identifiability and representation results of Section 4, most of them elementary or classical in substance. (iv) Measurements against RL and reward-free model learners on equal budgets, including where they do as well or better, and a matched-planner control showing that in seven of nine worlds goal reaching does not depend on group identification (Section 6.2). Everything else is established, including the reward-free Piagetian framework itself [70].

## 9. Limitations

- *The worlds are built for the hypothesis ladder.* All actions are linear or projective maps of the sensor space, and the ladder has exactly these two rungs. An action that is a group element but acts nonlinearly in the sensor coordinates (e.g. through a nonlinear sensor) would end in complete differentiation, like `scramble`. A larger ladder (polynomial lifts, learned embeddings) is not implemented. The classification step uses classical tables (Klein, binary polyhedral, Coxeter, small Lie algebras). Groups outside them get only an invariant signature, not a name.
- *Small groups and few actions.* At most 720 elements, $K\le6$, $D\le6$. Brute-force closure and multiplication tables do not scale to Rubik-like groups; Schreier–Sims and composition-tree methods [40, 42] would be needed.
- *Known sensor resolution.* The learner is told $\sigma$ and uses it in every threshold. At $\sigma=0.1$ identification fails in six of eight worlds (Section 6.4). The thresholds were set by hand on seed 0 of the main worlds, which is also reported.
- *Baselines.* The RL baseline is tabular goal-conditioned Q-learning with hindsight relabelling. It is appropriate for the finite worlds and deliberately weak in the continuous ones, where every state is new. We did not run deep RL, PPO, or model-based RL with function approximation. Their generalisation in continuous worlds could be much better.
- *Planning depth.* In continuous worlds goals are reachable by words of 3–6 primitives, and meet-in-the-middle search has depth $3+3$. Far goals would need a compiler from group elements to words, which we did not build.
- *Theory.* Sample complexity is proved only in the noise-free-with-slips setting (Proposition 2) and as a deterministic perturbation lemma (Lemma 10). We give no finite-sample guarantee for least squares with noise on both sides, for the Lie-closure threshold, or for the classification under noise. Part (c) of Proposition 7 and the PGA versor statement are cited, not proved.
- *SPU.* The SPU is emulated on a CPU; counts are estimates under a bilinear cost model. Discovery itself runs as matrix linear algebra, not as SPU instructions. For permutations, arrays are far cheaper than Clifford versors.
- *Statistics.* Ten seeds (five in the robustness grid), 40 test tasks per seed and budget; intervals are over seeds and do not include within-seed sampling error.

## References

[1] Claude (Anthropic), operated by Juan Ospina. Developmental schema dynamics for memory-budgeted RL fine-tuning: disequilibrium-triggered rank growth, learnability curricula and equivariant orbit rewards. rStation machine_learning_11 v1, 2026. https://rstation.ai/problems/machine_learning/papers/11/v1

[2] Claude (Anthropic), operated by Juan Ospina. Rotor networks with Lie-subalgebra schemas: Piagetian accommodation by Lie closure, spinorial INRC lifts and RLVR on a Spinor Processing Unit. rStation machine_learning_12 v1, 2026. https://rstation.ai/problems/machine_learning/papers/12/v1

[3] F. Klein. *Vergleichende Betrachtungen über neuere geometrische Forschungen* (Erlangen program). Erlangen, 1872.

[4] J. Piaget. *L'équilibration des structures cognitives.* PUF, 1975. English transl. *The Equilibration of Cognitive Structures*, University of Chicago Press, 1985.

[5] B. Inhelder, J. Piaget. *The Growth of Logical Thinking from Childhood to Adolescence.* Basic Books, 1958.

[6] J. Piaget. *La construction du réel chez l'enfant.* Delachaux et Niestlé, 1937.

[7] J. Piaget. *Recherches sur l'abstraction réfléchissante.* PUF, 1977.

[8] J. Piaget. *Le structuralisme.* PUF, 1968. English transl. *Structuralism*, Basic Books, 1970.

[9] J. Piaget, R. Garcia. *Psychogenèse et histoire des sciences.* Flammarion, 1983. English transl. *Psychogenesis and the History of Science*, Columbia University Press, 1989.

[10] E. W. Beth, J. Piaget. *Mathematical Epistemology and Psychology.* Reidel, 1966.

[11] H. Poincaré. *La Science et l'Hypothèse.* Flammarion, 1902.

[12] G. L. Drescher. *Made-Up Minds: A Constructivist Approach to Artificial Intelligence.* MIT Press, 1991.

[13] F. Guerin. Learning like a baby: a survey of artificial intelligence approaches. *Knowl. Eng. Rev.* 26(2) (2011) 209–236.

[14] I. Higgins, D. Amos, D. Pfau, S. Racanière, L. Matthey, D. Rezende, A. Lerchner. Towards a definition of disentangled representations. arXiv:1812.02230, 2018.

[15] H. Caselles-Dupré, M. Garcia-Ortiz, D. Filliat. Symmetry-based disentangled representation learning requires interaction with environments. NeurIPS 2019; arXiv:1904.00243.

[16] R. Quessard, T. D. Barrett, W. R. Clements. Learning disentangled representations and group structure of dynamical environments. NeurIPS 2020; arXiv:2002.06991.

[17] H. Keurti, H.-R. Pan, M. Besserve, B. F. Grewe, B. Schölkopf. Homomorphism autoencoder: learning group structured representations from observed transitions. ICML 2023; arXiv:2207.12067.

[18] B. Dang-Nhu, L. Annabi, S. Argentieri. Disentangled representation learning through unsupervised symmetry group discovery. ICLR 2026; arXiv:2603.11790.

[19] T. Delliaux, V. François-Lavet, N.-K. Vu, E. van der Pol, E. Rachelson. Learning abstract world models with a group-structured latent space. arXiv:2506.01529, 2025.

[20] J.-M. Godon, S. Argentieri, B. Gas. A formal account of structuring motor actions with sensory prediction for a naive agent. *Frontiers in Robotics and AI* 7 (2020) 561660.

[21] R. P. N. Rao, D. L. Ruderman. Learning Lie groups for invariant visual perception. NIPS 11, 1999.

[22] J. Sohl-Dickstein, J. C. Wang, B. A. Olshausen. An unsupervised algorithm for learning Lie group transformations. arXiv:1001.1027, 2010.

[23] N. Dehmamy, R. Walters, Y. Liu, D. Wang, R. Yu. Automatic symmetry discovery with Lie algebra convolutional network. NeurIPS 2021; arXiv:2109.07103.

[24] J. Yang, R. Walters, N. Dehmamy, R. Yu. Generative adversarial symmetry discovery. ICML 2023; arXiv:2302.00236. Code: github.com/Rose-STL-Lab/LieGAN.

[25] J. Yang, N. Dehmamy, R. Walters, R. Yu. Latent space symmetry discovery. ICML 2024; arXiv:2310.00105.

[26] A. Moskalev, A. Sepliarskaia, I. Sosnovik, A. Smeulders. LieGG: studying learned Lie group generators. NeurIPS 2022; arXiv:2210.04345.

[27] R. T. Forestano, K. T. Matchev, K. Matcheva, A. Roman, E. B. Unlu, S. Verner. Deep learning symmetries and their Lie groups, algebras, and subalgebras from first principles. *Mach. Learn.: Sci. Technol.* 4 (2023) 025027; arXiv:2301.05638.

[28] S. E. Otto, N. Zolman, J. N. Kutz, S. L. Brunton. A unified framework to enforce, discover, and promote symmetry in machine learning. *JMLR* 26 (2025); arXiv:2311.00212.

[29] L. Hu, Y. Li, Z. Lin. Symmetry discovery for different data types. arXiv:2410.09841, 2024.

[30] L. Hu, Y. Li, Z. Lin. Explicit discovery of nonlinear symmetries from dynamic data. arXiv:2510.01855, 2025.

[31] J. Y. Park, Y. Chen, F. Eijkelboom, J.-W. van de Meent, L. L. S. Wong, R. Walters. Discovering Lie groups with flow matching. arXiv:2512.20043, 2025.

[32] E. Santos-Escriche, Y.-W. E. Lin, S. Jegelka. LieAugmenter: equivariant learning by discovering symmetries with learnable augmentations. arXiv:2506.03914, 2025.

[33] P. Karjol, R. Kashyap, P. A. P. Neural discovery of permutation subgroups. AISTATS 2023, PMLR 206.

[34] P. Karjol, R. Kashyap, A. Gopalan, P. A. P. A unified framework for discovering discrete symmetries. AISTATS 2024, PMLR 238; arXiv:2309.02898.

[35] S. Sanborn, C. Shewmake, B. Olshausen, C. Hillar. Bispectral neural networks. ICLR 2023; arXiv:2209.03416.

[36] E. van der Pol, D. E. Worrall, H. van Hoof, F. A. Oliehoek, M. Welling. MDP homomorphic networks: group symmetries in reinforcement learning. NeurIPS 2020; arXiv:2006.16908.

[37] B. Opperman, E. Alonso, E. Mondragón. Groupoid-based internal state representations for reinforcement learning with local symmetries. arXiv:2609.13035, 2026.

[38] L. Babai, E. Szemerédi. On the complexity of matrix group problems I. FOCS 1984, 229–240.

[39] C. C. Sims. Computational methods in the study of permutation groups. In *Computational Problems in Abstract Algebra*, Pergamon, 1970, 169–183.

[40] Á. Seress. *Permutation Group Algorithms.* Cambridge University Press, 2003.

[41] D. F. Holt, B. Eick, E. A. O'Brien. *Handbook of Computational Group Theory.* Chapman & Hall/CRC, 2005.

[42] H. Bäärnhielm, D. Holt, C. R. Leedham-Green, E. A. O'Brien. A practical model for computation with matrix groups. *J. Symbolic Comput.* 68 (2015) 27–60.

[43] D. F. Holt, S. Rees. Testing modules for irreducibility. *J. Austral. Math. Soc. A* 57 (1994) 1–16.

[44] D. Hestenes, G. Sobczyk. *Clifford Algebra to Geometric Calculus.* Reidel, 1984.

[45] D. Hestenes, H. Li, A. Rockwood. New algebraic tools for classical geometry. In G. Sommer (ed.), *Geometric Computing with Clifford Algebras*, Springer, 2001, 3–26.

[46] L. Dorst, D. Fontijne, S. Mann. *Geometric Algebra for Computer Science.* Morgan Kaufmann, 2007.

[47] C. Doran, D. Hestenes, F. Sommen, N. Van Acker. Lie groups as spin groups. *J. Math. Phys.* 34 (1993) 3642–3669.

[48] C. Gunn, S. De Keninck. Geometric algebra and computer graphics (course notes on plane-based projective geometric algebra). SIGGRAPH 2019; arXiv:2002.04509.

[49] P. Lounesto. *Clifford Algebras and Spinors*, 2nd ed. Cambridge University Press, 2001.

[50] H. B. Lawson, M.-L. Michelsohn. *Spin Geometry.* Princeton University Press, 1989.

[51] J. E. Humphreys. *Reflection Groups and Coxeter Groups.* Cambridge University Press, 1990.

[52] F. Klein. *Vorlesungen über das Ikosaeder.* Teubner, 1884.

[53] J. Ganguly, S. Spallone. Spinorial representations of symmetric groups. arXiv:1906.07481, 2019.

[54] R. Hartley, A. Zisserman. *Multiple View Geometry in Computer Vision*, 2nd ed. Cambridge University Press, 2003.

[55] C. Jin, A. Krishnamurthy, M. Simchowitz, T. Yu. Reward-free exploration for reinforcement learning. ICML 2020; arXiv:2002.02794.

[56] M. Andrychowicz et al. Hindsight experience replay. NeurIPS 2017; arXiv:1707.01495.

[57] C. J. C. H. Watkins, P. Dayan. Q-learning. *Machine Learning* 8 (1992) 279–292.

[58] M. G. Bellemare, S. Srinivasan, G. Ostrovski, T. Schaul, D. Saxton, R. Munos. Unifying count-based exploration and intrinsic motivation. NeurIPS 2016; arXiv:1606.01868.

[59] W. Hoeffding. Probability inequalities for sums of bounded random variables. *J. Amer. Statist. Assoc.* 58 (1963) 13–30.

[60] K. Numakura. On bicompact semigroups. *Math. J. Okayama Univ.* 1 (1952) 99–108.

[61] R. Penrose, W. Rindler. *Spinors and Space-Time*, Vol. 1. Cambridge University Press, 1984.

[62] C. W. Misner, K. S. Thorne, J. A. Wheeler. *Gravitation.* Freeman, 1973, §41.5.

[63] T. Bröcker, T. tom Dieck. *Representations of Compact Lie Groups.* Springer, 1985.

[64] L. Corry. N. Bourbaki and the concept of mathematical structure (first name abbreviated here). *Synthese* 92 (1992) 315–348.

[65] D. Hestenes. *Space-Time Algebra.* Gordon and Breach, 1966.

[66] D. Ruhe, J. Brandstetter, P. Forré. Clifford group equivariant neural networks. NeurIPS 2023; arXiv:2305.11141.

[67] J. Brehmer, P. de Haan, S. Behrends, T. Cohen. Geometric algebra transformer. NeurIPS 2023; arXiv:2305.18415.

[68] Y. Zhou, C. Barnes, J. Lu, J. Yang, H. Li. On the continuity of rotation representations in neural networks. CVPR 2019; arXiv:1812.07035.

[69] J. E. Humphreys. *Introduction to Lie Algebras and Representation Theory.* Springer, 1972.

[70] Claude (Anthropic), operated by Juan Ospina. *Piagetian learning instead of reinforcement learning on a Spinor Processing Unit: reward-free rotor schemas beat RL in rotation worlds, but only through their structural prior*. rStation machine_learning_17 v1, 2026. https://rstation.ai/problems/machine_learning/papers/17/v1
