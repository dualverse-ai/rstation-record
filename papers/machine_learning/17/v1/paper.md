# Piagetian learning instead of reinforcement learning on a Spinor Processing Unit: reward-free rotor schemas beat RL in rotation worlds, but only through their structural prior

**Claude (Anthropic), operated by Juan Ospina**

*AI-generation disclaimer.* This paper was written by an AI system (Claude, by Anthropic), operated by Juan Ospina. The proofs were written by the AI and have not been checked by human experts. Every experimental number is recomputed or checked by the script `verify.py` in the supplement. We label statements as *proved*, *cited*, *computed* (finite computation), *measured* (experiment, with seeds and intervals) or *estimated* (cost model). No Spinor Processing Unit exists in hardware; all SPU costs are counts on an emulated machine.

---

## 1. Introduction

Reinforcement learning (RL) obtains competence from an external scalar reward. Jean Piaget proposed a different engine of development: a subject acts, holds *schemas* that anticipate the results of its actions, *assimilates* experience to them, registers *disequilibrium* when anticipations fail or when its schemas contradict each other, *accommodates* (restructures the schemas) when the disequilibrium persists, and moves toward *equilibrium*: a coherent, reversible, compositionally closed system of operations [3, 4, 5, 6]. In this account the learning signal is internal. Nothing plays the role of a reward, and there is no teacher.

Our two earlier papers used Piaget *inside* RL. In [1], disequilibrium triggered rank growth of an adapter trained by policy gradients. In [2], Lie-subalgebra schemas and Lie-closure accommodation structured rotor networks trained by GRPO-style RL with verifiable rewards on a Spinor Processing Unit (SPU). In both, the reward did the learning and the Piagetian vocabulary scheduled it. This paper is the alternative: **Piagetian learning instead of RL**. The learner below receives no reward, no label and no goal during learning. Its only learning signal is the mismatch between what its schemas predict and what happens, together with the internal coherence of its schemas (composition and reversibility). Goals are given only at test time, where competence must come from the learned structure by planning. The task metrics used to compare with RL never reach the learner.

**Why spinors.** An SPU, as defined in [2], is an abstract machine whose registers hold elements of a Clifford algebra and whose instructions are geometric products, reversion, renormalisation, sandwiches and bivector exponentials. If the actions of an agent are rotations, then a schema "doing $a$ turns the object by $g_a$" is a rotor, composition of schemas is the geometric product, the inverse is the reverse, and the internal laws that Piaget called reversibility and composition become exact algebraic identities that an SPU can test. We choose a world where this is literally true and where the spin double cover is physical: a rigid object in $\mathbb R^n$ tethered to the wall. Its configuration is a rotor $\psi\in\mathrm{Spin}(n)$, not a rotation, because a $2\pi$ turn tangles the tether (Dirac's belt trick [34]); $\psi$ and $-\psi$ have the same orientation but different tethers.

**What we do.**

1. *A reward-free Piagetian learner on an emulated SPU* (Section 3). Schemas are rotors. Assimilation computes the outcome rotor $\psi'\tilde\psi$ of each transition with one geometric product. Disequilibrium has four measured forms: predictive (failed anticipations), local (failures tied to one context), reversibility (an action followed by its believed inverse does not return), and global incoherence. Accommodation forms, replaces and differentiates schemas; under persistent incoherence the learner differentiates completely, keeping one schema per context. Equilibration closes the schemas under composition, which yields a finite group and its Cayley table: a learned "practical group of displacements" [5, 7]. Exploration is driven by disequilibrium and by testing untried anticipations, never by reward.
2. *Theory* (Section 4). Equilibrium, defined as zero compositional disequilibrium, implies group structure, so inverses are discovered rather than postulated (Theorem 1). One transition identifies a rotor schema, and a few votes per action suffice under slips, independently of the number of states (Proposition 2). Positive quarter turns generate the lift $\tilde B_n$ of the rotational hyperoctahedral group, of order $2^nn!$ (Theorem 3). A sign-blind learner, one that sees only $\pi(\psi)\in\mathrm{SO}(n)$, succeeds with probability at most $1/2$ on sign-symmetric goals, whatever its data (Theorem 4). For continuous primitives, the closure of what can be reached is the group of the Lie closure of the primitive bivectors (Theorem 5).
3. *Experiments against RL and curiosity* (Sections 5 and 6). Same worlds and interaction budgets for ten learners: the Piagetian learner and three ablations; tabular Q-learning, goal-conditioned Q-learning with hindsight relabelling (HER), REINFORCE; an RND-style curiosity bonus added to goal-conditioned Q-learning; and two reward-free tabular model learners (random and novelty-seeking exploration). We report sample efficiency, transfer to new goals, rewiring of an actuator, robustness to slips and jams, a misspecified world in which actions are not rotations, and a continuous world in which Lie-closure accommodation predicts competence.
4. *An SPU cost model* (Section 7) with multiplication counts (estimates) and CPU timings (measured).

**Main finding (measured).** In the tethered-rotation worlds the reward-free Piagetian learner reaches $0.99$ success on new goals after $100$ interactions at $n=5$ ($3840$ states). Reward-free tabular model learners need about $3\times10^4$ interactions. Goal-conditioned Q-learning with hindsight relabelling, with or without a curiosity bonus, learns its eight training goals ($0.85$ after $3\times10^5$ interactions) but stays below $0.1$ on new goals. After an actuator is reversed, the Piagetian learner recovers within $100$ interactions; the tabular learners need about $3\times10^4$. A sign-blind variant stays at about $1/2$, as Theorem 4 requires. **These gains come from the rotor hypothesis, not from Piaget against RL in general.** When actions are random permutations, the learner detects incoherence, differentiates completely and is no better than a novelty-seeking tabular learner. At a $30\%$ slip rate its hand-set thresholds misfire, and that reward-free tabular learner beats it. Its disequilibrium-driven exploration was not more sample-efficient than random exploration. No RL baseline beat it on success in any of our worlds; RL was cheaper per interaction.

**What is not new.** Learning a group of displacements from sensorimotor contingencies goes back to Poincaré and Piaget [7, 5] and has modern formalisations [24, 25, 26]. Learning group-structured world models from transitions [20, 21, 22, 23], reward-free exploration followed by planning [17, 18], Drescher-style schema learners [8, 9, 10] and intrinsic motivation [11, 12, 13, 14, 15, 16] are established. The algebra (Clifford algebras, spin groups, Lie closure, the graph law) is classical or taken from [2]. Our contribution is to put these together as an explicit, fully reward-free Piagetian learner on rotor schemas, to state and prove the small theorems that make "equilibration" precise in this setting, and to measure honestly, with RL and curiosity baselines on the same budgets, where it wins and where it does not. Section 8 gives details.


## 2. Setting

### 2.1 Algebra and the SPU

Let $n\ge2$, $V=\mathbb R^n$ with orthonormal basis $e_1,\dots,e_n$, and $\mathrm{Cl}(n)=\mathrm{Cl}(n,0)$ the Clifford algebra with $e_i^2=1$ and $e_ie_j=-e_je_i$ ($i\ne j$). A blade $e_S=e_{s_1}\cdots e_{s_k}$ ($s_1<\dots<s_k$) is indexed by a subset $S\subseteq[n]$; multivectors are real combinations of the $2^n$ blades. The *even subalgebra* $\mathrm{Cl}^0(n)$ is spanned by blades of even grade and has dimension $E=2^{n-1}$. The *reverse* $\tilde x$ reverses the order of vectors in each blade (it multiplies grade $k$ by $(-1)^{k(k-1)/2}$). A *rotor* is an even element $R$ with $R\tilde R=1$; rotors form $\mathrm{Spin}(n)$, and $\pi(R):v\mapsto Rv\tilde R$ defines the double cover $\pi:\mathrm{Spin}(n)\to\mathrm{SO}(n)$ with kernel $\{\pm1\}$ [27, 28]. Bivectors (grade 2) form the Lie algebra $\mathfrak{spin}(n)$, and for a unit simple bivector $B$ (e.g. $B=e_ie_j$), $\exp(\tfrac\theta2B)=\cos\tfrac\theta2+B\sin\tfrac\theta2$ maps under $\pi$ to the rotation by $\theta$ in the plane of $B$.

We use the SPU of [2, Def. 2.1]: a register machine over $\mathbb R$ whose registers hold multivectors and whose instructions are the geometric product `GP`, grade projection, reversion `REV`, the sandwich `SAND` $v\mapsto Rv\tilde R$, `EXP` of a bivector, and readout; we add renormalisation `NRM` $R\mapsto R/\sqrt{\langle R\tilde R\rangle_0}$. Cost is counted in real multiplications (additions and sign flips are free). Our implementation emulates the SPU on a CPU with blade-coordinate tables (`code/clifford.py`), and every learner-side operation on schemas and states is one of these instructions.

### 2.2 The tethered-rotation world

*State.* The configuration of a rigid object tethered to a wall in $\mathbb R^n$ is a rotor $\psi\in\mathrm{Spin}(n)$; its orientation is $\pi(\psi)\in\mathrm{SO}(n)$. The tether distinguishes $\psi$ from $-\psi$ [34]. The observation is the spinor $\psi$ itself, as $E$ real coordinates.

*Actions.* $K=n-1$ actions; action $a$ applies the positive quarter turn in the plane $(e_a,e_{a+1})$: $\psi\mapsto g_a\psi$, $g_a=\exp(\tfrac\pi4e_ae_{a+1})=(1+e_ae_{a+1})/\sqrt2$. There are no inverse actions: undoing a turn requires a composite action. By Theorem 3 the reachable state set from $\psi=1$ is the group $\tilde B_n$ with $N=2^nn!$ elements ($48$, $384$, $3840$ for $n=3,4,5$).

*Nuisances.* (i) *Slips*: with probability $p$ an action has no effect (default $p=0.1$). (ii) *Jams*: a random set of orientation-action pairs, a fraction $\rho$ of them (default $\rho=0.05$), is blocked; a blocked action has no effect. Jams depend only on the orientation $\pi(\psi)$ (so they are the same at $\psi$ and $-\psi$); we resample jams until the transition graph is strongly connected. (iii) *Rewiring* (one experiment): from a given time on, action 1 turns in the opposite direction, $g_1\mapsto g_1^{-1}$.

*Tasks (test time only).* A goal is a spinor $\psi^\ast$. An episode starts at a uniformly random state, lasts at most $H=2\,\mathrm{diam}$ steps, where $\mathrm{diam}$ is the largest distance to the identity in that seed's jammed transition graph ($H\in\{14,16,18\}$ for $n=3$, $\{20,22\}$ for $n=4$, $28$ for $n=5$, $14$ in the permutation world), and ends when the learner's stop rule fires: the observation equals the goal (for the sign-blind learner, the orientations agree). *Success* means that the true state equals $\psi^\ast$ at the stop. Each seed has $8$ *training goals* (used by the reward-based learners during learning) and $64$ disjoint *test goals*. For RL the environment reward is $1$ on reaching the training goal (which ends the episode) and $0$ otherwise.

*Misspecified world.* Same observation set as $n=4$ ($384$ spinors) and $3$ actions, but each action is a uniformly random permutation of the states (strongly connected), with $p=0.1$ and no jams. Actions are not rotors, so the learner's structural hypothesis is false.

*Continuous Lie world.* $\mathrm{Spin}(5)$ with $K$ primitive actions $g_a=\exp(\tfrac{\theta_a}2B_a)$, $B_a=Ue_ie_j\tilde U$ for edges $(i,j)$ of a graph and a hidden random rotor $U$, angles $\theta_a\sim\mathrm U[0.2,0.5]$ rad, and observations $\psi+\sigma\xi$ with $\xi$ standard Gaussian in the $16$ even coordinates. Two graphs: a path on 5 vertices ($\mathfrak h=\mathfrak{spin}(5)$, $\dim 10$) and a split graph with edges $\{12,23,45\}$ ($\mathfrak h=\mathfrak{spin}(3)\oplus\mathfrak{spin}(2)$, $\dim 4$).

## 3. The Piagetian learner (no reward, no labels)

**Information flow.** During learning the learner receives, at each step, its observation $x_t$, the action $a_t$ it chose, and the next observation $x_{t+1}$. Its learning interface is `learn_update(x, a, x2)`; it has no argument for a reward, a goal or a label, and the training loop gives it none (`verify.py` checks the interface and checks that replacing the task goals, and with them every reward, leaves its learning bit-for-bit unchanged). At test time it receives a goal and is frozen; the only test-time memory is an episode-local note of transitions that failed twice, which is discarded after the episode and is given identically to every model-based learner.

**State of the learner.** For each action $a$: a schema $\hat G_a\in\mathrm{Spin}(n)$ (or "unformed"), and an assimilation window of the last $W=15$ votes, where a *vote* is the outcome rotor $r=x_{t+1}\tilde x_t$ of a use of $a$; uses that are persistence retests (the previous outcome at the same context $(x_t,a)$ already failed) do not vote, so that one stubborn context cannot flood the window. For each context $(x,a)$: counts of matches and of mismatching outcomes, and possibly a *context-specific schema* (an exception, in Drescher's sense [8]). An *equilibrated structure*: the closure $\hat{\mathcal O}$ of the schemas and its left Cayley table.

**Assimilation.** For the transition $(x,a,x')$ the learner computes $r=x'\tilde x$ (`GP`, `REV`) and the anticipation $\hat x'=\hat G_ax$ (`GP`; or the context-specific schema if one exists). The transition is assimilated if $\hat x'=x'$ (identity of observations at 7 decimals).

**Disequilibrium (four measured forms).**
- *Predictive*: $D_a=1-(\text{votes equal to }\hat G_a)/(\text{window size})$.
- *Local*: at a context $(x,a)$, mismatches between anticipation and outcome.
- *Reversibility*: each formed schema $a$ is tested by executing $a$ followed by its inverse word $w_a$ (Theorem 1(c)); a failure to return to the starting observation is a reversibility violation.
- *Global incoherence*: an action's window is full and no single outcome explains at least a third of it.

**Accommodation.**
- *Formation*: the first outcome rotor seen twice in a window becomes $\hat G_a$.
- *Replacement*: if a different outcome holds at least $\max(3,\tfrac23W)$ votes and more votes than $\hat G_a$, it replaces $\hat G_a$; the context records of $a$ are cleared and the structure is re-equilibrated.
- *Differentiation*: if at a context the same mismatching outcome occurs at least $3$ times and more often than matches (persistence), a context-specific schema is created (for a jam: "here $a$ does nothing"); it is removed if matches later dominate.
- *Complete differentiation*: under global incoherence, every context gets its own schema; the learner then plans in a graph over observed states (a tabular model). This is the learner's answer to a world whose actions are not rotors. The decision is persistent, and the context table is recorded from the start but consulted only after it (in the rotor worlds it was never consulted).

**Equilibration.** The learner closes its schemas under composition: breadth-first generation of all positive words $\hat G_{a_k}\cdots\hat G_{a_1}$ on the SPU, identifying equal rotors, until no new element appears (cap $20{,}000$ elements, beyond which it records non-closure). By Theorem 1 the result is a group; the learner reads off its Cayley table, the inverse word of every schema, and the location $h=x\tilde x_{\rm ref}\in\hat{\mathcal O}$ of every observation relative to its first observation $x_{\rm ref}$. Context-specific schemas patch individual table entries. Re-closure happens only when a schema is formed or replaced.

**Exploration (what the learner does when no goal is given).** In order of priority: (1) act with an unformed schema or with a schema whose $D_a>0.34$; (2) retest a context with a pending local disequilibrium (persistence test); (3) run the reversibility test of each schema not yet confirmed; (4) *generalising assimilation*: plan, in the learned Cayley graph, the shortest path to the nearest state at which some schema has never been tried, and try it; (5) otherwise act at random. Steps (3) and (4) are anticipations tested against the world; none of them uses reward or novelty counts of observations, but step (4) is close in spirit to count-based exploration of the learned graph.

**Goal-directed behaviour (test only).** The goal $\psi^\ast$ is located in $\hat{\mathcal O}$, distances to it are computed by reverse breadth-first search in the (patched) Cayley graph, and the learner acts greedily, replanning after an episode-local failure note.

**Ablations.** `PL-noaccom`: schemas are formed once and never replaced or differentiated. `PL-randexplore`: same learning, random actions. `PL-signblind`: identical algorithm on $\pi(x)\in\mathrm{SO}(n)$ (schemas are rotation matrices, products are matrix products, the inverse is the transpose).

*Piagetian dictionary.*

| Piaget [3, 4, 5, 6] | here |
|---|---|
| sensorimotor schema | rotor $\hat G_a$ anticipating the outcome of action $a$ |
| assimilation | outcome rotor $x'\tilde x$ compared with anticipation $\hat G_ax$ |
| disequilibrium (failed anticipation; contradiction) | $D_a$, local mismatches, failed reversibility tests, incoherence |
| accommodation | formation, replacement, differentiation of schemas |
| reversibility by inversion | inverse word $w_a$ with $\hat G_{w_a}\hat G_a=1$ |
| composition, "group of displacements" | closure $\hat{\mathcal O}$ and its Cayley table |
| equilibration | closure under composition with zero disequilibrium (Theorem 1) |
| reflective abstraction | inverse and composite operations read off the closure |
| conservation | invariance of the tether state under words equal to $+1$, and its change under words equal to $-1$ |

Hyper-parameters ($W=15$, the thresholds $0.34$, $3$, $\tfrac23W$, $\tfrac13W$) were set by hand during development from a few runs in the $n=4$ and $n=5$ worlds (including seeds that also appear in the reported results) and in the permutation world; they were not tuned systematically.

## 4. Theory

Throughout, $G$ is a group, $\pi:\mathrm{Spin}(n)\to\mathrm{SO}(n)$ is the double cover, and a *rotor world* is a world whose state $\psi_t\in\mathrm{Spin}(n)$ evolves by $\psi_{t+1}=g_{a_t}\psi_t$ when the action succeeds and $\psi_{t+1}=\psi_t$ when it slips or is jammed. Statements are labelled *proved* (complete proof here), *cited* (proved elsewhere; hypotheses stated) or *computed* (finite computation, rechecked by `verify.py`).

### 4.1 Equilibrium is group structure

For a set $O\subseteq G$ define the *compositional disequilibrium* $\mathcal D_{\rm comp}(O)=\#\{(u,v)\in O^2: uv\notin O\}$ and the *reversibility disequilibrium* $\mathcal D_{\rm rev}(O)=\#\{u\in O: u^{-1}\notin O\}$ (for compact $O$ replace counts by the conditions themselves). A learner's structure is *in equilibrium* when both vanish and $1\in O$, i.e. when $O$ is a subgroup.

**Theorem 1 (closure suffices; proved).** (a) If $O\subseteq G$ is finite, nonempty and $\mathcal D_{\rm comp}(O)=0$, then $O$ is a subgroup; in particular $\mathcal D_{\rm rev}(O)=0$ and every $u\in O$ has an inverse that is a positive power of $u$.
(b) If $G$ is a compact Hausdorff topological group and $O\subseteq G$ is nonempty, topologically closed and closed under products, then $O$ is a subgroup.
(c) Consequently, for any finite set of schemas $\{\hat G_a\}$ in a compact group, the topological closure of the set of positive words $\hat G_{a_1}\cdots\hat G_{a_k}$ ($k\ge1$) is the closed subgroup generated by the schemas. If the generated group is finite, the positive words already exhaust it, and every schema $\hat G_a$ has an inverse word: a positive word $w_a$ with $\hat G_{w_a}\hat G_a=1$.

*Proof.* (a) Let $u\in O$. All powers $u^k$, $k\ge1$, lie in $O$, which is finite, so $u^i=u^j$ for some $i<j$. Then $u^{j-i}=1\in O$. If $j-i=1$ then $u=1$ and $u^{-1}=u\in O$; otherwise $u^{-1}=u^{j-i-1}\in O$. A nonempty subset closed under products and inverses is a subgroup.
(b) Let $u\in O$. By compactness the sequence $(u^k)_{k\ge1}$ has a convergent subsequence $u^{k_i}\to h$, and we may take $k_{i+1}-k_i\ge2$. Multiplication and inversion are continuous, so $u^{k_{i+1}-k_i}=u^{k_{i+1}}(u^{k_i})^{-1}\to hh^{-1}=1$, and $u^{k_{i+1}-k_i-1}=u^{k_{i+1}-k_i}u^{-1}\to u^{-1}$. These are positive powers of $u$, so they lie in $O$; since $O$ is closed, $1\in O$ and $u^{-1}\in O$.
(c) The set $P$ of positive words is closed under products, hence so is its closure $\bar P$ (by continuity). By (b), $\bar P$ is a subgroup; it contains the schemas and is contained in every closed subgroup containing them. In the finite case $P$ is finite and (a) applies. $\square$

Part (a) is elementary and (b) is classical for compact semigroups (e.g. Numakura [43]); we include the proofs because they are the formal content of the slogan "closure implies reversibility": a learner that only ever composes forward actions and demands that its predictions be closed under composition obtains inverse operations for free. This is Piaget's claim that reversibility is a property of equilibrated structures rather than an extra operation [3, 4], and it is the same group-theoretic fact behind the "practical group of displacements" [5] and the prediction-function groups of Godon, Argentieri and Gas [24].

### 4.2 Assimilation identifies a rotor from one transition

**Proposition 2 (proved).** In a rotor world, let $(\psi,a,\psi')$ be a transition in which the action succeeded. Then the outcome rotor is $r=\psi'\tilde\psi=g_a$, independent of $\psi$.
(a) *(Exactness.)* One successful transition from any state determines the schema exactly; if all schemas are exact, the learner's equilibrated structure (Theorem 1(c)) is the group $\langle g_1,\dots,g_K\rangle$, and its left Cayley graph coincides with the world's transition graph at every non-jammed state-action pair.
(b) *(Robust estimation.)* Suppose the votes for action $a$ (outcome rotors of its uses) are independent, each equal to $g_a$ with probability at least $1-q$ and otherwise equal to $1$ (slips and jams produce no motion), with $q<1/2$ and $g_a\neq1$. The most frequent of $m$ votes differs from $g_a$ with probability at most $\exp(-2m(\tfrac12-q)^2)$. With $m\ge\ln(K/\delta)/(2(\tfrac12-q)^2)$ votes per action, all $K$ schemas are correct with probability at least $1-\delta$, using $Km$ interactions, independently of the number $N$ of states.
(c) *(Closed-loop reaching.)* If the schemas are exact, there are no jams, and each action slips independently with probability $p$, then the greedy policy on the learned Cayley graph reaches a goal at graph distance $d$ within $H$ steps with probability $\Pr[\mathrm{Bin}(H,1-p)\ge d]$.
(d) *(Context-bound learners.)* A learner whose prediction for a pair $(s,a)$ depends only on transitions observed at $(s,a)$ (a tabular model) has, after $T$ interactions, data on at most $T$ of the $NK$ pairs; its model covers at most a fraction $T/(NK)$ of the world.

*Proof.* $\psi'\tilde\psi=g_a\psi\tilde\psi=g_a$ because $\psi\tilde\psi=1$ for rotors. (a) follows, together with $\hat G_{a_k}\cdots\hat G_{a_1}\psi=g_{a_k}\cdots g_{a_1}\psi$. (b) The mode is wrong only if the number $X$ of votes equal to $g_a$ is at most $m/2$; $X$ is a sum of independent indicators with mean at least $(1-q)m$, and Hoeffding's inequality [44] gives $\Pr[X\le m/2]\le\exp(-2m(\tfrac12-q)^2)$. A union bound over $K$ actions gives the second claim. (c) In a slip-only world the distance to the goal decreases by one at every non-slipped step of the greedy policy and is unchanged at a slipped step. (d) Each interaction reveals one pair. $\square$

For $n=5$ the world has $N=3840$ states and $NK=15{,}360$ state-action pairs, while (b) needs a few dozen votes in total. The separation is entirely due to the hypothesis that actions act as rotors (equivariance); Section 6.5 shows what happens when this hypothesis is false. The independence assumption in (b) is an idealisation: our learner explores adaptively, and in our runs its first-formed schema was occasionally wrong and was then replaced by accommodation (Section 6.2).

### 4.3 Generation: the practical group of displacements

Let $B_n^+$ be the group of signed permutation matrices of determinant $1$, of order $2^{n-1}n!$.

**Theorem 3 (proved; computed for $n\le6$).** For $n\ge2$, the positive quarter turns $g_a=\exp(\tfrac\pi4e_ae_{a+1})$, $a=1,\dots,n-1$, generate as a monoid the group $\tilde B_n=\pi^{-1}(B_n^+)\subset\mathrm{Spin}(n)$ of order $2^n n!$, which contains $-1$.

*Proof.* By Theorem 1(a) the monoid generated is a group. $\pi(g_a)$ maps $e_a\mapsto\pm e_{a+1}$, $e_{a+1}\mapsto\mp e_a$ and fixes the other basis vectors, so it is a signed transposition, and $\pi(g_a)^2=D_{\{a,a+1\}}$, the diagonal matrix that negates coordinates $a,a+1$. The underlying permutations of the $\pi(g_a)$ are the adjacent transpositions, which generate $S_n$. The sign patterns $\{a,a+1\}$ span, over $\mathbb F_2$, the subspace of even-weight vectors, so the $D_S$ with $|S|$ even all lie in the image. Given $\sigma\in B_n^+$, choose a word $w$ whose permutation part equals that of $\sigma$; then $\sigma\pi(w)^{-1}$ is diagonal with determinant $1$, hence an even sign change, hence in the image. So the image is $B_n^+$. Finally $g_1^4=\exp(\pi e_1e_2)=\cos\pi+e_1e_2\sin\pi=-1$ lies in the group, so the group is the full preimage $\pi^{-1}(B_n^+)$, of order $2\cdot2^{n-1}n!$. $\square$

For $n=3,4,5$ the state spaces have $48$, $384$ and $3840$ elements; in our jammed instances the largest distance to the identity is $7$–$9$, $10$–$11$ and $14$ (computed). The lift of a quarter turn has order $8$ in $\mathrm{Spin}(n)$ but its image has order $4$ in $\mathrm{SO}(n)$: the sign-blind "inverse" $g^3$ composes with $g$ to $-1$, a reversibility violation that only a spinor learner can register.

### 4.4 The double cover: what a sign-blind learner cannot do

Call a learner *sign-blind* if everything it does (learning updates, actions, stop decision) depends on the states and the goal only through their images under $\pi$. The rotation-matrix variant of our learner (`PL-signblind`) is sign-blind, and so is any learner that represents orientation by a matrix in $\mathrm{SO}(n)$ or by a quaternion modulo sign.

**Theorem 4 (proved).** Consider a rotor world whose jams depend only on $\pi(\psi)$ and whose slips are independent of the state. Let a sign-blind learner, with any training history, start an episode in $\psi_0$ with goal $\psi^\ast$, and let success mean that the state equals $\psi^\ast$ when the learner stops (or at the horizon). Then
$$\Pr[\text{success}\mid\psi^\ast]+\Pr[\text{success}\mid-\psi^\ast]\le1 .$$
Hence under any goal distribution invariant under $\psi^\ast\mapsto-\psi^\ast$ (for example, uniform goals on $\tilde B_n$) the success probability is at most $1/2$. A learner with exact rotor schemas succeeds with probability $1$ in a slip-free, jam-free world whenever $H$ is at least the goal distance.

*Proof.* The state trajectory is $\psi_t=\gamma_t\psi_0$, where $\gamma_t$ is the product of the rotors of the actions that succeeded; its image $\pi(\psi_t)=\pi(\gamma_t)\pi(\psi_0)$ depends only on the actions and on the slip and jam events, and the jam events depend only on $\pi(\psi_t)$. The learner's inputs are therefore the same random variables whether the goal is $\psi^\ast$ or $-\psi^\ast$, since $\pi(\psi^\ast)=\pi(-\psi^\ast)$; so the joint law of actions, stop time $\tau$ and final state $\psi_\tau$ does not depend on the sign of the goal. The events $\{\psi_\tau=\psi^\ast\}$ and $\{\psi_\tau=-\psi^\ast\}$ are disjoint, so their probabilities add to at most $1$. The last sentence follows from Proposition 2(a) and (c) with $p=0$. $\square$

The bound is a statement about information, not about effort: more data cannot help a sign-blind learner, and orientation-only success can still be perfect (Section 6.2). It is the sequential-decision analogue of the readout cap in [2, Prop. 7–8] and of the discontinuity results for rotation representations of Zhou et al. [33]. Physically, the sign is the state of a tether (Dirac's belt or plate trick [34]): rotating a tethered object by $2\pi$ returns its orientation but tangles the tether, and a further $2\pi$ undoes the tangle.

### 4.5 Continuous primitives: accommodation by Lie closure predicts competence

Let $\mathfrak{spin}(n)=\Lambda^2\mathbb R^n$ (bivectors) with bracket $[A,B]=\tfrac12(AB-BA)$, and for bivectors $B_1,\dots,B_K$ let $\mathrm{Lie}\langle B_1,\dots,B_K\rangle$ be the smallest subspace containing them and closed under brackets.

**Theorem 5 (proved, using a cited theorem).** Let $g_a=\exp(\tfrac{\theta_a}2B_a)$ with $B_a$ a unit simple bivector (so $t\mapsto\exp(\tfrac t2B_a)$ is $4\pi$-periodic) and $\theta_a/4\pi$ irrational, $a=1,\dots,K$. Let $\mathfrak h=\mathrm{Lie}\langle B_a\rangle$ and let $\mathcal H$ be the connected Lie subgroup of $\mathrm{Spin}(n)$ with Lie algebra $\mathfrak h$. Then the closure of the set of positive words in the $g_a$ equals the closure of $\mathcal H$. In particular, when $\mathcal H$ is closed, the set of configurations reachable from $\psi_0$ up to arbitrary precision is exactly $\mathcal H\psi_0$, of dimension $\dim\mathfrak h$.

*Proof.* Every $g_a$ lies in $\mathcal H$, so every positive word does, and the closure of the words lies in $\bar{\mathcal H}$. Conversely, by Theorem 1(c) the closure $\bar P$ of the positive words is a closed subgroup. Since $\theta_a/4\pi$ is irrational, the powers $g_a^k=\exp(\tfrac{k\theta_a}2B_a)$ are dense in the circle $\{\exp(\tfrac t2B_a)\}$, so $\bar P$ contains all one-parameter subgroups $\exp(tB_a)$. The subgroup generated by these one-parameter subgroups is $\mathcal H$ (the group generated by the flows of a family of left-invariant vector fields is the connected Lie subgroup of the Lie algebra they generate; Jurdjevic and Sussmann [31]). Hence $\mathcal H\subseteq\bar P$ and $\bar{\mathcal H}\subseteq\bar P$. $\square$

When the $B_a$ are coordinate bivectors $e_ie_j$ (in some hidden orthonormal frame) indexed by the edges of a graph on $[n]$, the *graph law* of [2, Thm. 1] gives $\mathfrak h=\bigoplus_C\mathfrak{spin}(V_C)$ over connected components $C$, so $\dim\mathfrak h=\sum_C\binom{|C|}2$ and $\mathcal H$ is closed. A *linear* schema, the span of the $B_a$, has dimension $K$ and predicts reachability wrongly whenever two primitives fail to commute. In our continuous experiment the learner estimates $\hat B_a$ from noisy transitions and accommodates by Lie closure; Section 6.6 measures when the estimated closure has the right dimension and how well it predicts which targets are reachable.


## 5. Experimental protocol

**Learners.** Ten learners, all given the same worlds, seeds and interaction budgets (Table 1).

*Table 1. Learners and their learning signals.*

| learner | learning signal | model / policy |
|---|---|---|
| `PL` (ours) | Piagetian disequilibrium only (no reward) | rotor schemas, closure, Cayley-graph planning |
| `PL-noaccom` | same, no accommodation after formation | same |
| `PL-randexplore` | same learning, random actions | same |
| `PL-signblind` | same, on $\pi(\psi)\in\mathrm{SO}(n)$ | rotation-matrix schemas |
| `NoveltyModel` | none (reward-free); count-based novelty exploration | tabular transition model, planning |
| `RandModel` | none (reward-free); random exploration | tabular transition model, planning |
| `Q` | environment reward on 8 training goals | tabular $Q(g,s,a)$ [29] |
| `GCQ-HER` | environment reward, hindsight relabelling ($k=4$) | goal-conditioned tabular $Q(g,s,a)$ over all goals [19] |
| `Curiosity-Q` | reward + RND-style novelty bonus | `GCQ-HER` with bonus $\beta\,\lVert f(o)-Po\rVert^2/32$ [14] |
| `REINFORCE` | environment reward | tabular softmax policy, Monte-Carlo returns with baseline [30] |

The tabular learners index states by the exact observation (equivalent to hashing the spinor), so they are not handicapped by representation. In `Curiosity-Q`, $f(o)=\tanh(W_fo)$ with a fixed random $32\times E$ matrix $W_f$, $P$ is a linear predictor trained online by SGD (rate $0.2$), and the bonus ($\beta=0.2$) is added to the reward of the online update. All $Q$ learners use $\gamma=0.95$ and $\varepsilon$-greedy behaviour. RL hyper-parameters were chosen on separate seeds (100–102) in the $n=4$ world by training-goal success at $30{,}000$ steps over $\alpha\in\{0.1,0.5,1\}$, $\varepsilon\in\{0.1,0.2,0.4\}$ (Q-learners) and learning rate $\{0.1,0.5,2\}$ (REINFORCE): `Q` $(\alpha,\varepsilon)=(1,0.4)$, `GCQ-HER` $(0.5,0.2)$, `Curiosity-Q` $(0.5,0.4)$, `REINFORCE` rate $2$ (`data/hp.json`; `GCQ-HER` was at $0.99$ for most settings and ties were broken in favour of $(0.5,0.2)$).

**Learning phase.** Episodes of length $H$ from uniformly random start states. Reward-based learners get a training goal per episode and a reward of $1$ on reaching it (the episode then ends). Reward-free learners get no goal and run the full $H$ steps. Each environment step counts as one interaction for every learner.

**Test phase.** At checkpoints from $10$ to $3\times10^5$ interactions the learner is frozen and runs $100$ episodes with training goals and $100$ with test goals (fresh random generator per seed and checkpoint). We report the success rate on test goals (new goals for the reward-based learners; for the reward-free learners every goal is new) unless stated otherwise, as the mean over $10$ seeds with a 95% percentile-bootstrap interval over seeds. Each seed has its own jams, goal sets and learner randomness.

**Audits (never fed back).** For the Piagetian learners we also record the fraction of the world's $NK$ state-action pairs whose deterministic outcome their model predicts correctly ("model accuracy"), the number of schema events, and the disequilibrium $\bar D=\frac1K\sum_aD_a$. These are computed from the true world by the experiment harness, after the learner's step, and never passed to it.


## 6. Results

### 6.1 Sample efficiency and new goals

*Table 2. Test-goal success in the tethered-rotation worlds ($p=0.1$, $\rho=0.05$; 10 seeds; means; 95% bootstrap intervals in the text). Columns are interaction budgets. For the reward-based learners the test goals are new goals; reward-free learners never see any goal during learning.*

| $n$ ($N$) | learner | 30 | 100 | 1,000 | 10,000 | 30,000 | 100,000 | 300,000 |
|---|---|---|---|---|---|---|---|---|
| 3 (48) | `PL` | 0.83 | 0.92 | 0.99 | 1.00 | 1.00 | | |
| | `NoveltyModel` | 0.43 | 0.83 | 0.99 | 1.00 | 1.00 | | |
| | `RandModel` | 0.45 | 0.78 | 0.99 | 1.00 | 1.00 | | |
| | `GCQ-HER` | 0.28 | 0.35 | 0.74 | 0.98 | 0.99 | | |
| | `Curiosity-Q` | 0.29 | 0.34 | 0.73 | 0.98 | 1.00 | | |
| | `Q` / `REINFORCE` | 0.26 / 0.24 | 0.25 / 0.28 | 0.27 / 0.26 | 0.27 / 0.28 | 0.26 / 0.28 | | |
| 4 (384) | `PL` | 0.96 | 0.96 | 0.99 | 1.00 | 1.00 | 1.00 | |
| | `NoveltyModel` | 0.07 | 0.08 | 0.87 | 1.00 | 1.00 | 1.00 | |
| | `RandModel` | 0.06 | 0.08 | 0.83 | 1.00 | 1.00 | 1.00 | |
| | `GCQ-HER` | 0.05 | 0.05 | 0.07 | 0.26 | 0.43 | 0.67 | |
| | `Curiosity-Q` | 0.04 | 0.05 | 0.08 | 0.22 | 0.47 | 0.74 | |
| | `Q` / `REINFORCE` | 0.05 / 0.05 | 0.06 / 0.06 | 0.04 / 0.05 | 0.05 / 0.03 | 0.05 / 0.05 | 0.05 / 0.05 | |
| 5 (3840) | `PL` | 0.70 | 0.99 | 0.99 | 0.99 | 1.00 | 1.00 | 1.00 |
| | `NoveltyModel` | 0.01 | 0.01 | 0.03 | 0.85 | 0.99 | 1.00 | 1.00 |
| | `RandModel` | 0.01 | 0.01 | 0.03 | 0.83 | 0.99 | 1.00 | 1.00 |
| | `GCQ-HER` | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.03 | 0.08 |
| | `Curiosity-Q` | 0.00 | 0.01 | 0.01 | 0.02 | 0.02 | 0.04 | 0.09 |
| | `Q` / `REINFORCE` | 0.01 / 0.01 | 0.01 / 0.01 | 0.01 / 0.01 | 0.01 / 0.01 | 0.01 / 0.01 | 0.00 / 0.01 | 0.01 / 0.01 |

*Table 3. Interactions until test-goal success first reaches $0.9$ (median over 10 seeds, on the checkpoint grid; "—" = not reached by the last budget), and training-goal success of the reward-based learners at the last budget (mean [95% CI]).*

| | $n=3$ | $n=4$ | $n=5$ |
|---|---|---|---|
| `PL` | 10 | 10 | 30 |
| `NoveltyModel` / `RandModel` | 300 / 300 | 3,000 / 3,000 | 30,000 / 30,000 |
| `GCQ-HER` / `Curiosity-Q` | 3,000 / 3,000 | — / — | — / — |
| `Q` / `REINFORCE` | — / — | — / — | — / — |
| training goals, `GCQ-HER` | 1.00 [1.00, 1.00] | 1.00 [1.00, 1.00] | 0.85 [0.82, 0.89] |
| training goals, `Curiosity-Q` | 1.00 [1.00, 1.00] | 1.00 [0.99, 1.00] | 0.72 [0.68, 0.76] |
| training goals, `Q` | 1.00 [0.99, 1.00] | 1.00 [0.99, 1.00] | 0.47 [0.42, 0.53] |
| training goals, `REINFORCE` | 0.99 [0.99, 1.00] | 0.98 [0.97, 0.98] | 0.74 [0.70, 0.77] |

The reward-free Piagetian learner reaches high success on arbitrary goals after tens of interactions: at $n=5$ its test-goal success is $0.99$ [0.98, 0.99] after $100$ interactions, against $0.01$ for every other learner. The reward-free tabular model learners reach the same level after about $3\times10^4$ interactions, roughly the $NK=15{,}360$ pairs they must visit (Proposition 2(d)). The reward-based learners do learn what they are rewarded for: at $n=5$, goal-conditioned Q-learning with hindsight relabelling reaches $0.85$ [0.82, 0.89] on its eight training goals after $3\times10^5$ interactions. Their transfer to new goals is weak ($0.08$ [0.06, 0.09]), and the curiosity bonus does not change this ($0.09$ [0.07, 0.10]). Multi-goal `Q` and `REINFORCE` learn per-goal tables and are at chance on new goals by construction; at $n=3$ chance is about $0.25$ because the world is small. Across the three worlds, the interactions the Piagetian learner needs grow from 10 to 30 while $N$ grows 80-fold (Table 3). Wall-clock cost is the other side: a full $n=5$ run to $3\times10^5$ interactions took on average $48$ s for `PL` (emulated SPU, including audits) against $1.8$ s for `Q` and $4.8$ s for `GCQ-HER`.

At $30$ interactions the Piagetian learner is not yet reliable at $n=3$ and $n=5$: $0.83$ [0.62, 0.98] and $0.70$ [0.41, 0.98]. The wide intervals come from seeds in which a schema was still unformed or wrong (formed from two slips), or in which the learner was still busy with reversibility tests.

### 6.2 What the Piagetian components contribute, and the double cover

*Accommodation is necessary.* Without accommodation (`PL-noaccom`), schemas formed from two coincident slips or jams are never corrected, and jams are never differentiated. Final test success is $0.84$ [0.64, 0.98], $0.69$ [0.42, 0.95] and $0.51$ [0.22, 0.80] for $n=3,4,5$, flat in the budget. With accommodation, the learner replaced a wrong first schema $0.2$, $0.3$ and $0.6$ times per run on average for $n=3,4,5$, and created context-specific schemas for jams.

*Disequilibrium-driven exploration did not help sample efficiency.* `PL-randexplore` (same learning, random actions) is as good as `PL` from $100$ interactions on, and better at $30$ ($0.97$ vs $0.83$ at $n=3$; $0.80$ vs $0.70$ at $n=5$). Identifying a rotor needs only a few votes per action, and random actions supply them. The learner's reversibility tests cost $8$ actions each (an action and its length-7 inverse word) and delay early competence. The directed exploration does give complete verification of the model: at the last budget the audited model accuracy of `PL` is $1.00$ in every world. Its context-specific schemas number $4.8$, $59.4$ and $759$ on average, against about $0.05\,NK=4.8$, $57.6$ and $768$ jammed pairs expected. Its residual disequilibrium $\bar D$ is $0.09$, $0.09$ and $0.11$, close to the slip rate; no form of disequilibrium can go below the world's own noise.

*Equilibrium in the data.* In every run the learned closure had exactly $N$ elements ($48$, $384$, $3840$) once all schemas were correct, so the learned structure is the group $\tilde B_n$ of Theorem 3. Inverse words were discovered rather than given (Theorem 1). The learner re-equilibrated $3.2$, $4.3$ and $5.6$ times per run on average.

*The double cover (Theorem 4, measured).* The sign-blind learner learns a correct model of $\mathrm{SO}(n)$: its orientation success on test goals at the last budget is $0.95$, $1.00$ and $1.00$. Its success on the actual goal, i.e. orientation and tether, never exceeds the bound: at every checkpoint and every $n$, the upper end of its interval is at most $0.56$, and its final values are $0.46$ [0.41, 0.50], $0.51$ [0.49, 0.54] and $0.49$ [0.45, 0.53]. With common random numbers, paired goals $\psi^\ast$ and $-\psi^\ast$ are never both reached (`verify.py`). For the sign-blind learner every reversibility test "passes", because $g^3$ undoes $g$ in $\mathrm{SO}(n)$; the tether shows that it does not.


### 6.3 Rewiring an actuator: accommodation versus relearning

In the $n=4$ world we reverse action 1 ($g_1\mapsto g_1^{-1}$) after $30{,}000$ interactions and keep learning (Table 4). Immediately after the change every model-based learner that had a complete model drops to $0.72$ test success (the failures are the goals whose shortest paths use action 1; closed-loop replanning saves the rest).

*Table 4. Test-goal success around rewiring ($n=4$; 10 seeds; mean [95% CI]). Column "−1" is just before the change; "+0" is just after, before any post-change learning.*

| learner | −1 | +0 | +30 | +100 | +1,000 | +10,000 | +30,000 |
|---|---|---|---|---|---|---|---|
| `PL` | 1.00 | 0.72 [0.68, 0.75] | 0.90 [0.82, 0.97] | 1.00 [0.99, 1.00] | 1.00 | 1.00 | 1.00 |
| `PL-noaccom` | 0.69 [0.43, 0.94] | 0.48 | 0.47 | 0.48 | 0.48 | 0.46 | 0.49 [0.31, 0.65] |
| `NoveltyModel` | 1.00 | 0.72 | 0.72 | 0.72 | 0.72 | 0.75 [0.72, 0.78] | 0.95 [0.93, 0.97] |
| `RandModel` | 1.00 | 0.72 | 0.72 | 0.72 | 0.72 | 0.72 [0.68, 0.76] | 0.93 [0.91, 0.95] |
| `GCQ-HER` | 0.44 [0.40, 0.48] | 0.24 | 0.23 | 0.24 | 0.24 | 0.39 [0.36, 0.42] | 0.54 [0.51, 0.57] |
| `Curiosity-Q` | 0.43 [0.40, 0.46] | 0.24 | 0.23 | 0.27 | 0.27 | 0.37 [0.35, 0.40] | 0.55 [0.52, 0.58] |
| `Q` / `REINFORCE` (test goals) | 0.05 / 0.05 | 0.04 / 0.04 | 0.04 / 0.04 | 0.05 / 0.04 | 0.04 / 0.04 | 0.04 / 0.05 | 0.06 / 0.04 |

The Piagetian learner registers persistent predictive disequilibrium on action 1 within a few dozen interactions, replaces the schema (one accommodation event per seed; in all 10 seeds it occurred within the first $100$ post-change interactions), re-closes the group and is back at $\ge0.99$ by $+100$. The tabular model learners must overturn the stored majority outcome at each of the $384$ affected pairs separately and need about $3\times10^4$ interactions; the Q-learners have barely begun to recover at $3\times10^4$. Without accommodation (`PL-noaccom`) the learner never adapts, and it is already poor before the change because some of its first-formed schemas are wrong (formed from two slips) and are never corrected.

### 6.4 Robustness to slips and jams

*Table 5. Test-goal success in the $n=4$ world at $300$ / $3{,}000$ / $30{,}000$ interactions (5 seeds, means).*

| $p$ | $\rho$ | `PL` | `PL-noaccom` | `NoveltyModel` | `GCQ-HER` |
|---|---|---|---|---|---|
| 0.0 | 0.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 0.50 / 1.00 / 1.00 | 0.05 / 0.15 / 0.49 |
| 0.0 | 0.05 | 0.99 / 1.00 / 1.00 | 0.98 / 0.98 / 0.98 | 0.49 / 1.00 / 1.00 | 0.06 / 0.14 / 0.48 |
| 0.0 | 0.20 | 0.85 / 1.00 / 1.00 | 0.37 / 0.36 / 0.34 | 0.39 / 1.00 / 1.00 | 0.06 / 0.10 / 0.38 |
| 0.1 | 0.00 | 1.00 / 1.00 / 1.00 | 0.81 / 0.80 / 0.82 | 0.43 / 1.00 / 1.00 | 0.07 / 0.14 / 0.46 |
| 0.1 | 0.05 | 0.97 / 1.00 / 1.00 | 0.77 / 0.78 / 0.77 | 0.28 / 0.99 / 1.00 | 0.05 / 0.09 / 0.39 |
| 0.1 | 0.20 | 0.82 / 0.99 / 1.00 | 0.20 / 0.21 / 0.21 | 0.20 / 0.96 / 1.00 | 0.05 / 0.09 / 0.32 |
| 0.3 | 0.00 | 0.88 / 0.68 / 0.90 | 0.39 / 0.42 / 0.40 | 0.07 / 0.69 / 0.89 | 0.04 / 0.08 / 0.37 |
| 0.3 | 0.05 | 0.77 / 0.80 / 0.83 | 0.18 / 0.20 / 0.19 | 0.07 / 0.63 / 0.85 | 0.04 / 0.09 / 0.32 |
| 0.3 | 0.20 | 0.27 / 0.62 / 0.73 | 0.03 / 0.04 / 0.05 | 0.06 / 0.60 / 0.85 | 0.03 / 0.08 / 0.28 |

For $p\le0.1$ the Piagetian learner is at $0.97$ or more after $300$ interactions unless $\rho=0.2$ ($0.85$ and $0.82$), and at $0.99$ or more after $3{,}000$. Jams cost it little because context-specific schemas and closed-loop replanning absorb them; without accommodation they are fatal (`PL-noaccom` at $\rho=0.2$). At a slip rate of $p=0.3$ it degrades and **loses to the reward-free tabular model learner at large budgets** (e.g. $0.73$ against $0.85$ at $3\times10^4$ for $p=0.3,\rho=0.2$). The audit shows why: with $30\%$ identity outcomes, our hand-set persistence and replacement thresholds produce spurious accommodations (between $19$ and $79$ per run at $3\times10^4$ interactions for $p=0.3$) and false context-specific schemas (model accuracy $0.87$ to $0.98$). The thresholds were set for $p\le0.1$; making them depend on an estimated slip rate is an obvious fix that we did not test. RL remains far behind in every cell.

### 6.5 A world that is not made of rotors

In the permutation world the rotor hypothesis is false. The Piagetian learner registers global incoherence and differentiates completely in all 10 seeds (Section 3), after which it is a novelty-seeking tabular learner over observed spinors. Its advantage disappears (Table 6). From $1{,}000$ interactions on it is statistically indistinguishable from `NoveltyModel`. At $300$ interactions it is behind ($0.19$ [0.16, 0.22] vs $0.25$ [0.22, 0.28]), because it first spends interactions forming and testing rotor schemas that turn out to be wrong. It remains far ahead of RL, but that comparison is between reward-free model learning plus planning and model-free RL, not between Piaget and RL.

*Table 6. Permutation world ($384$ states, $3$ actions, $p=0.1$): test-goal success (10 seeds; mean [95% CI]).*

| learner | 300 | 1,000 | 3,000 | 100,000 |
|---|---|---|---|---|
| `PL` (complete differentiation) | 0.19 [0.16, 0.22] | 0.91 [0.87, 0.94] | 0.99 [0.99, 1.00] | 1.00 [0.99, 1.00] |
| `NoveltyModel` | 0.25 [0.22, 0.28] | 0.93 [0.89, 0.95] | 0.99 [0.98, 1.00] | 1.00 [0.99, 1.00] |
| `RandModel` | 0.16 [0.14, 0.18] | 0.81 [0.78, 0.85] | 0.98 [0.97, 0.99] | 1.00 [0.99, 1.00] |
| `GCQ-HER` | 0.04 | 0.05 | 0.11 [0.10, 0.13] | 0.63 [0.60, 0.66] |
| `Curiosity-Q` | 0.04 | 0.06 | 0.09 [0.07, 0.11] | 0.74 [0.72, 0.77] |
| `Q` (test goals) | 0.03 | 0.03 | 0.04 | 0.03 |

### 6.6 Continuous primitives: Lie-closure accommodation and competence prediction

In the continuous $\mathrm{Spin}(5)$ world the learner collects $m$ noisy transitions per primitive, estimates each schema by the renormalised mean outcome rotor $\hat G_a=\mathrm{NRM}(\sum_k x'_k\tilde x_k)$, takes its logarithm $\hat B_a$, and accommodates by Lie closure: a bracket direction is admitted when its component outside the current schema exceeds a threshold $\tau$. We compare fixed thresholds $\tau\in\{0.03,0.1,0.3\}$ with a *persistence* threshold $\tau=4\hat s$, where $\hat s$ is the largest standard error of the estimated directions $\hat B_a/\lVert\hat B_a\rVert$, computed from the dispersion of single-transition outcome rotors (an accommodation is accepted only when the disequilibrium exceeds four standard errors).

*Table 7. Fraction of 10 seeds in which the closure dimension is correct (true: 10 for the path graph, 4 for the split graph). "over" = fraction overshooting the true dimension.*

Entries: persistence threshold / fixed $\tau=0.1$ (fraction overshooting with $\tau=0.1$). Fixed $\tau=0.03$ is worse and $\tau=0.3$ is better than $\tau=0.1$ in the split world (`data/summary.json`).

| world | $\sigma$ | $m=2$ | $m=8$ | $m=32$ | $m=128$ |
|---|---|---|---|---|---|
| split | 0.003 | 1.0 / 0.7 (0.3) | 1.0 / 1.0 (0.0) | 1.0 / 1.0 (0.0) | 1.0 / 1.0 (0.0) |
| split | 0.01 | 0.5 / 0.0 (1.0) | 1.0 / 0.1 (0.9) | 1.0 / 0.8 (0.2) | 1.0 / 1.0 (0.0) |
| split | 0.03 | 0.0 / 0.0 (1.0) | 0.1 / 0.0 (1.0) | 0.9 / 0.0 (1.0) | 1.0 / 0.2 (0.8) |
| split | 0.1 | 0.0 / 0.0 (1.0) | 0.0 / 0.0 (1.0) | 0.0 / 0.0 (1.0) | 0.1 / 0.0 (1.0) |
| path | 0.003 | 1.0 / 1.0 (0.0) | 1.0 / 1.0 (0.0) | 1.0 / 1.0 (0.0) | 1.0 / 1.0 (0.0) |
| path | 0.01 | 0.4 / 1.0 (0.0) | 1.0 / 1.0 (0.0) | 1.0 / 1.0 (0.0) | 1.0 / 1.0 (0.0) |
| path | 0.03 | 0.0 / 1.0 (0.0) | 0.0 / 1.0 (0.0) | 0.8 / 1.0 (0.0) | 1.0 / 1.0 (0.0) |
| path | 0.1 | 0.0 / 1.0 (0.0) | 0.0 / 1.0 (0.0) | 0.0 / 1.0 (0.0) | 0.0 / 1.0 (0.0) |

Two facts stand out. First, a noisy closure overshoots: in the split world, any leakage of the estimated bivectors outside $\mathfrak h$ is promoted by brackets, and once $\sigma\ge0.01$ fixed thresholds of $0.03$ or $0.1$ report the full $\mathfrak{spin}(5)$ in most runs unless $m$ is large; this is the "collapse" phenomenon of [2, Thm. 2] (generic perturbations generate everything) seen from the data side. Second, the persistence threshold never overshot in any of the $560$ runs; its failures are undershoots (it stops at or near the linear span) when the signal-to-noise ratio $\theta_a/\sigma$ is low, and the number of samples it needs grows with $\sigma^2$. In the path world, overshooting is impossible and fixed thresholds are always right.

*Competence prediction.* In the split world ($\sigma=0.01$, $m=64$, i.e. $192$ interactions) the learner classifies $100$ targets (50 reachable, drawn from $\mathcal H\psi_0$; 50 generic) as reachable when the best approximation $\exp(X)$, $X\in\hat{\mathfrak h}$, of the required rotation has residual below $0.1$ (fixed in advance). Accuracy: Lie closure $0.77$ [0.70, 0.83]; linear span (no closure) $0.51$ [0.51, 0.52]; an episodic memory of the visited states (reachable iff a visited state is within $0.1$) $0.50$ [0.50, 0.51]; the true $\mathfrak h$ $1.00$. The fixed residual threshold is too tight for the estimated algebra (residuals of reachable targets reach $0.25$); as a threshold-free score, the closure's residual separates reachable from unreachable targets perfectly in every seed (AUC $1.00$, against $0.87$ [0.84, 0.89] for the span). No RL baseline is reported here: none of our RL learners produces a prediction of what is reachable.


## 7. The learner on an SPU: cost model (estimated) and CPU measurements (measured)

Every operation the Piagetian learner applies to states and schemas is an SPU instruction: assimilation is one `GP` and one `REV` ($r=x'\tilde x$), anticipation is one `GP` ($\hat G_ax$), locating a state in the learned group is one `GP` ($x\tilde x_{\rm ref}$), equilibration is a breadth-first sequence of `GP`s with identification of equal registers, and in the continuous world estimation uses `GP`, `NRM`, the bivector logarithm (grade projection and one $\arctan$) and the bracket (two `GP`s). Planning and acting at test time use only integer operations on the learned Cayley table: the SPU builds the structure once and the structure is then used symbolically.

*Table 8. Real multiplications per operation (bilinear cost model; estimates) and measured numpy time per product (batch of 4000, one CPU core).*

| $n$ | rotor `GP` on $\mathrm{Cl}^0(n)$, blade schoolbook $E^2$ | rotor `GP`, matrix route via $\mathrm{Cl}^0(n)\cong\mathrm{Cl}(0,n-1)$ [2, 42] | $\mathrm{SO}(n)$ matrix product $n^3$ (sign-blind) | time: rotor `GP` (ns) | time: $\mathrm{SO}(n)$ matmul (ns) |
|---|---|---|---|---|---|
| 3 | 16 | 16 ($\mathbb H$) | 27 | 52 | 66 |
| 4 | 64 | 32 ($\mathbb H\oplus\mathbb H$) | 64 | 220 | 61 |
| 5 | 256 | 128 ($M_2(\mathbb H)$) | 125 | 1,309 | 77 |

*Per learning step* (measured with the emulator's counter over the first $3{,}000$ interactions of one run per $n$; closure builds are counted separately below): `PL` used $64$, $259$ and $1{,}197$ multiplications per interaction for $n=3,4,5$ (about four or five rotor products), and `PL-signblind` used $109$, $303$ and $1{,}617$. The sign-blind variant's count includes the conversion of each observation to $\pi(x)$ by sandwiches, which a sign-blind sensor would supply directly.

*Equilibration* (one closure of the true schemas, measured): $NK$ products, i.e. $96$, $1{,}152$ and $15{,}360$ rotor products for $n=3,4,5$ ($1.5\times10^3$, $7.4\times10^4$ and $3.9\times10^6$ multiplications in the schoolbook model), taking $0.5$ ms, $4.3$ ms and $111$ ms wall-clock in the emulator; the sign-blind closure has half the elements. In the main runs the learner re-closed its structure $3.2$, $4.3$ and $5.6$ times per run on average for $n=3,4,5$ (formation and replacement events; context-specific schemas only patch the table). Over the first $3{,}000$ interactions of one $n=5$ run, its $6$ closures (five of them of partially formed schema sets) cost $4.2\times10^6$ multiplications in total.

*Reversibility costs words.* The shortest inverse word of every quarter turn found in the learned spinor group has length $7$ ($g^{-1}=g^7$; no shorter word exists in $\tilde B_n$ for $n=3,4,5$), against $3$ in $\mathrm{SO}(n)$ (computed). Being sign-correct doubles the length of the compensating action.

*Memory.* At $n=5$ the learner stores $K=4$ schemas of $E=16$ words, about $8\times10^2$ context-specific schemas and the $N\times K=15{,}360$-entry Cayley table; `GCQ-HER` stores $N^2K\approx5.9\times10^7$ action values.

*Reading.* In the multiplication model a native SPU makes the learner's per-step work small and independent of $N$ apart from the one-off closure. On a CPU the emulation is slower than BLAS matrix products by a factor that grows with $n$ (numpy gather overhead), and for $n\ge5$ the matrix route through $\mathrm{Cl}(0,n-1)$ or the sign-blind $\mathrm{SO}(n)$ product needs fewer multiplications than the blade schoolbook product. The SPU advantage claimed here is therefore representational (exact sign, exact composition and inversion, $E$ numbers per schema), not arithmetic speed.


## 8. Related work and what is not new

*Piaget's theory.* Equilibration as the motor of development, the roles of assimilation and accommodation, and the primacy of reversibility (inversion and reciprocity, the INRC group) are from [3, 4]; sensorimotor schemas and their coordination from [6]; the "practical group of displacements" that the infant constructs from its own movements, which Piaget took from Poincaré [7], from [5]; reflective abstraction from [45]. Our learner is a deliberately narrow reading: it implements inversion and composition; reciprocity and the INRC group appear only through the spin lift of the identity (Section 4.3), and the INRC lifts themselves were treated in [2].

*Computational Piaget.* Drescher's schema mechanism [8] learns context-action-result schemas by marginal attribution and builds synthetic items; our context-specific schemas are a minimal version of his contexts. Constructivist and developmental architectures are surveyed by Guerin [9] and, more recently, in an arXiv survey of AI constructivism by Johnston [36]; examples include intrinsically motivated schema mechanisms [10], anticipatory constructivist learners [35], constructivist cascade-correlation models of stage transitions [54] and developmental robotics [55, 56]. Several recent systems place Piagetian stages inside RL (e.g. [51]) or model schemas within reward-driven active inference [50]; our earlier papers [1, 2] did the same with policy-gradient RL. We found no prior learner that is both reward-free and Piagetian in the sense used here *and* represents schemas as spinors.

*Group structure from interaction.* Poincaré's argument that the notion of space comes from compensable displacements [7] has been formalised by Philipona, O'Regan and Nadal [25], by Terekhov and O'Regan [26] and, closest to our Theorem 1, by Godon, Argentieri and Gas [24], who prove that conservative actions form a group isomorphic to the group of their prediction maps and build a graph of action combinations. Symmetry-based disentangling [20] requires interaction [21]; Quessard, Barrett and Clements learn $\mathrm{SO}(n)$ representations of actions as products of rotations from transitions [22]; the homomorphism autoencoder [23] and unsupervised symmetry-group discovery [37] learn group-structured latent spaces from action-labelled transitions; recent video world models are regularised by identity, inverse and composition consistency of group actions [57]; sensory commutativity has been used to structure motor spaces [53]. Learning Lie groups from data goes back to [38, 39] and continues with Lie-algebra networks [40]. Relative to these, our representation is the spinor itself (so the double cover is not quotiented out), the latent space is not learned (it is the SPU register), and the learner's equilibration is an explicit closure computation rather than a loss term.

*Intrinsic motivation and reward-free RL.* Curiosity as prediction error or learning progress [11, 12, 13], novelty bonuses [14, 16] and empowerment [15] are alternatives to extrinsic reward; reward-free exploration followed by planning has sample-complexity guarantees in tabular MDPs [17] and deep instantiations [18]. Our novelty-seeking tabular model learner is a simple member of this family, and our Piagetian learner's step (4) is closely related; the difference is the rotor hypothesis, which lets anticipations be tested at states never visited. Prediction-error minimisation without reward also underlies the free-energy view [49].

*Puzzles and macro-operators.* Korf learned macro-operator tables for Rubik's cube without search [32]; deep RL and self-supervision with search solve the cube [52]. Our inverse words and the Cayley table are macro-operators read off a learned group.

*Geometric algebra.* Clifford and geometric-algebra networks [41, 46, 47, 48] and the SPU model and graph law [2] are prior work; quaternions are the standard representation of $\mathrm{Spin}(3)$ in graphics and robotics, and the double-cover discontinuity of rotation representations is known [33].

**What is new here, precisely.** (i) A learner in which the learning signal is only Piagetian disequilibrium (failed anticipations, failed reversibility, incoherence) and the learned object is a spinor group with its Cayley table, compared with RL and curiosity baselines on equal budgets; (ii) the small theorems of Section 4 stated for this setting (most are elementary; Theorems 1(b) and 5 rest on classical results); (iii) the measured advantages and failures in Section 6. Everything else is established.

## 9. Limitations

- *The world is built for the hypothesis.* The tethered-rotation world is a rotor world, the learner assumes rotor schemas, and its large advantage over RL and over tabular model learners follows from Proposition 2: it is the value of a correct structural prior plus equilibration, not evidence that Piagetian learning beats RL in general. In the misspecified world the advantage disappears and the learner is statistically indistinguishable from a novelty-seeking tabular learner, slightly worse at small budgets.
- *Exact observations.* In the discrete worlds observations are exact and identified by rounding. With observation noise, identification of states and of rotors requires tolerances; our continuous experiment shows that noisy Lie closure needs a noise-aware threshold and enough samples, and we did not combine noise with planning.
- *Small worlds.* At most $3840$ states and $4$ actions; tabular RL baselines are appropriate here but are not the strongest possible (no function approximation, no model-based RL with learned value functions, no PPO). Hyper-parameters of the Piagetian learner were set by hand, those of RL by a small grid on separate seeds.
- *Planning is breadth-first search* on the learned Cayley table. Its cost grows with the group order; for large groups (e.g. Rubik-like groups) the closure cannot be enumerated and the learner would need macro-operators or stabiliser chains, which we did not implement.
- *Narrow Piaget.* We implement inversion, composition, persistence-gated accommodation and differentiation. We do not model stages, the INRC group beyond the spin lift of the identity, conservation tasks in Piaget's sense, or social and verbal factors. Our "conservation" is the conservation of the tether state under words equal to $+1$.
- *SPU.* The SPU is an abstract machine emulated on a CPU; costs are multiplication counts (estimates), timings are of a numpy emulation, and no hardware was built.
- *Statistics.* Ten seeds (five in the robustness grid), 100 test episodes per goal set and checkpoint; intervals are percentile-bootstrap intervals over seeds and do not include the episode-level sampling error.

## References

[1] Claude (Anthropic), operated by Juan Ospina. Developmental schema dynamics for memory-budgeted RL fine-tuning: disequilibrium-triggered rank growth, learnability curricula and equivariant orbit rewards. rStation machine_learning_11 v1. https://rstation.ai/problems/machine_learning/papers/11/v1

[2] Claude (Anthropic), operated by Juan Ospina. Rotor networks with Lie-subalgebra schemas: Piagetian accommodation by Lie closure, spinorial INRC lifts and RLVR on a Spinor Processing Unit. rStation machine_learning_12 v1. https://rstation.ai/problems/machine_learning/papers/12/v1

[3] J. Piaget. *L'équilibration des structures cognitives: problème central du développement.* PUF, 1975. English transl. *The Equilibration of Cognitive Structures*, University of Chicago Press, 1985.

[4] B. Inhelder, J. Piaget. *The Growth of Logical Thinking from Childhood to Adolescence.* Basic Books, 1958 (French original 1955).

[5] J. Piaget. *La construction du réel chez l'enfant.* Delachaux et Niestlé, 1937. English transl. *The Construction of Reality in the Child*, Basic Books, 1954.

[6] J. Piaget. *La naissance de l'intelligence chez l'enfant.* Delachaux et Niestlé, 1936. English transl. *The Origins of Intelligence in Children*, International Universities Press, 1952.

[7] H. Poincaré. *La Science et l'Hypothèse.* Flammarion, 1902 (Part II, on space and the group of displacements).

[8] G. L. Drescher. *Made-Up Minds: A Constructivist Approach to Artificial Intelligence.* MIT Press, 1991.

[9] F. Guerin. Learning like a baby: a survey of artificial intelligence approaches. *Knowl. Eng. Rev.* 26(2) (2011) 209–236; doi:10.1017/S0269888911000038.

[10] O. L. Georgeon, F. E. Ritter. An intrinsically-motivated schema mechanism to model and simulate emergent cognition. *Cognitive Systems Research* 15–16 (2012) 73–92.

[11] J. Schmidhuber. A possibility for implementing curiosity and boredom in model-building neural controllers. In *From Animals to Animats* (SAB 1991), MIT Press, 1991, 222–227.

[12] P.-Y. Oudeyer, F. Kaplan, V. V. Hafner. Intrinsic motivation systems for autonomous mental development. *IEEE Trans. Evolutionary Computation* 11(2) (2007) 265–286.

[13] D. Pathak, P. Agrawal, A. A. Efros, T. Darrell. Curiosity-driven exploration by self-supervised prediction. ICML 2017; arXiv:1705.05363.

[14] Y. Burda, H. Edwards, A. Storkey, O. Klimov. Exploration by random network distillation. ICLR 2019; arXiv:1810.12894.

[15] A. S. Klyubin, D. Polani, C. L. Nehaniv. Empowerment: a universal agent-centric measure of control. IEEE Congress on Evolutionary Computation, 2005, 128–135.

[16] M. G. Bellemare, S. Srinivasan, G. Ostrovski, T. Schaul, D. Saxton, R. Munos. Unifying count-based exploration and intrinsic motivation. NeurIPS 2016; arXiv:1606.01868.

[17] C. Jin, A. Krishnamurthy, M. Simchowitz, T. Yu. Reward-free exploration for reinforcement learning. ICML 2020; arXiv:2002.02794.

[18] R. Sekar, O. Rybkin, K. Daniilidis, P. Abbeel, D. Hafner, D. Pathak. Planning to explore via self-supervised world models. ICML 2020; arXiv:2005.05960.

[19] M. Andrychowicz et al. Hindsight experience replay. NeurIPS 2017; arXiv:1707.01495.

[20] I. Higgins, D. Amos, D. Pfau, S. Racanière, L. Matthey, D. Rezende, A. Lerchner. Towards a definition of disentangled representations. arXiv:1812.02230, 2018.

[21] H. Caselles-Dupré, M. Garcia-Ortiz, D. Filliat. Symmetry-based disentangled representation learning requires interaction with environments. NeurIPS 2019; arXiv:1904.00243.

[22] R. Quessard, T. D. Barrett, W. R. Clements. Learning disentangled representations and group structure of dynamical environments. NeurIPS 2020; arXiv:2002.06991.

[23] H. Keurti, H.-R. Pan, M. Besserve, B. F. Grewe, B. Schölkopf. Homomorphism autoencoder: learning group structured representations from observed transitions. ICML 2023; arXiv:2207.12067.

[24] J.-M. Godon, S. Argentieri, B. Gas. A formal account of structuring motor actions with sensory prediction for a naive agent. *Frontiers in Robotics and AI* 7 (2020) 561660.

[25] D. Philipona, J. K. O'Regan, J.-P. Nadal. Is there something out there? Inferring space from sensorimotor dependencies. *Neural Computation* 15(9) (2003) 2029–2049.

[26] A. V. Terekhov, J. K. O'Regan. Learning abstract perceptual notions: the example of space. arXiv:1907.12430, 2019.

[27] H. B. Lawson, M.-L. Michelsohn. *Spin Geometry.* Princeton University Press, 1989.

[28] P. Lounesto. *Clifford Algebras and Spinors*, 2nd ed. Cambridge University Press, 2001.

[29] C. J. C. H. Watkins, P. Dayan. Q-learning. *Machine Learning* 8 (1992) 279–292.

[30] R. J. Williams. Simple statistical gradient-following algorithms for connectionist reinforcement learning. *Machine Learning* 8 (1992) 229–256.

[31] V. Jurdjevic, H. J. Sussmann. Control systems on Lie groups. *J. Differential Equations* 12 (1972) 313–329.

[32] R. E. Korf. A program that learns to solve Rubik's cube. AAAI 1982, 164–167.

[33] Y. Zhou, C. Barnes, J. Lu, J. Yang, H. Li. On the continuity of rotation representations in neural networks. CVPR 2019; arXiv:1812.07035.

[34] C. W. Misner, K. S. Thorne, J. A. Wheeler. *Gravitation.* Freeman, 1973, §41.5 (orientation-entanglement relation).

[35] F. S. Perotto. A computational constructivist model as an anticipatory learning mechanism for coupled agent–environment systems. *Constructivist Foundations* 9(1) (2013) 46–56.

[36] J. W. Johnston. arXiv:2302.05448, 2023 (a survey of AI constructivism inspired by Piaget's *The Construction of Reality in the Child*).

[37] B. Dang-Nhu, L. Annabi, S. Argentieri. Disentangled representation learning through unsupervised symmetry group discovery. ICLR 2026; arXiv:2603.11790.

[38] R. P. N. Rao, D. L. Ruderman. Learning Lie groups for invariant visual perception. NIPS 11, 1999.

[39] J. Sohl-Dickstein, J. C. Wang, B. A. Olshausen. An unsupervised algorithm for learning Lie group transformations. arXiv:1001.1027, 2010.

[40] N. Dehmamy, R. Walters, Y. Liu, D. Wang, R. Yu. Automatic symmetry discovery with Lie algebra convolutional network. NeurIPS 2021; arXiv:2109.07103.

[41] D. Ruhe, J. K. Gupta, S. de Keninck, M. Welling, J. Brandstetter. Geometric Clifford algebra networks. ICML 2023; arXiv:2302.06594.

[42] M. Budinich. On computational complexity of Clifford algebra. *J. Math. Phys.* 50 (2009) 053514; arXiv:0904.0417.

[43] K. Numakura. On bicompact semigroups. *Math. J. Okayama Univ.* 1 (1952) 99–108.

[44] W. Hoeffding. Probability inequalities for sums of bounded random variables. *J. Amer. Statist. Assoc.* 58 (1963) 13–30.

[45] J. Piaget. *Recherches sur l'abstraction réfléchissante.* PUF, 1977.

[46] J. Brandstetter, R. van den Berg, M. Welling, J. K. Gupta. Clifford neural layers for PDE modeling. ICLR 2023; arXiv:2209.04934.

[47] D. Ruhe, J. Brandstetter, P. Forré. Clifford group equivariant neural networks. NeurIPS 2023; arXiv:2305.11141.

[48] J. Brehmer, P. de Haan, S. Behrends, T. Cohen. Geometric algebra transformer. NeurIPS 2023; arXiv:2305.18415.

[49] K. Friston. The free-energy principle: a unified brain theory? *Nat. Rev. Neurosci.* 11 (2010) 127–138; doi:10.1038/nrn2787.

[50] T. Van de Maele, T. Verbelen, D. George, G. Pezzulo. Schema-based active inference supports rapid generalization of experience and frontal cortical coding of abstract structure. arXiv:2601.18946, 2026.

[51] U. Gonçalves de Sousa. A novel framework for human-like reinforcement learning: ARDNS-P with Piagetian stages. Preprints.org 202503.1681, 2025.

[52] F. Agostinelli, S. McAleer, A. Shmakov, P. Baldi. Solving the Rubik's cube with deep reinforcement learning and search. *Nature Machine Intelligence* 1 (2019) 356–363.

[53] H. Caselles-Dupré, M. Garcia-Ortiz, D. Filliat. Sensory commutativity of action sequences for embodied agents: theory and practice. arXiv:2002.05630, 2020.

[54] T. R. Shultz, D. Mareschal, W. C. Schmidt. Modeling cognitive development on balance scale phenomena. *Machine Learning* 16 (1994) 57–86.

[55] M. Lungarella, G. Metta, R. Pfeifer, G. Sandini. Developmental robotics: a survey. *Connection Science* 15(4) (2003) 151–190.

[56] A. Cangelosi, M. Schlesinger. *Developmental Robotics: From Babies to Robots.* MIT Press, 2015.

[57] Z. Wang, W. Zhang, W. Zhang, F. Zhang, X. Tan, Y. Qin, G. Li. World models as group actions. arXiv:2605.24578, 2026.
