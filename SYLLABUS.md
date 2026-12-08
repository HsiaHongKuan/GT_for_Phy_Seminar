# Detailed Syllabus — Modern Group Theory in Physics Seminar (Spring 2027)

## Conceptual Roadmap

The 14-week curriculum is designed so that every foundational algebraic structure introduced in **Part I** pays off across *both* **Quantum Many-Body Physics (QMB)** and **Quantum Information (QI)** in **Parts II and III**:

```mermaid
flowchart TD
    W1["W1: Projective Reps & H2(G,U(1))"]
    W2["W2: Finite Groups, Characters & QFT"]
    W3["W3: Compact Lie Groups & Young Tableaux"]
    W4["W4: Schur-Weyl Duality (S_n <-> U(d))"]
    W5["W5: Pauli, Clifford & Symplectic Groups"]

    W6["W6: Space/Magnetic Groups & TQC"]
    W7["W7: Haar Randomness & Weingarten"]
    W8["W8: Symmetric TNS & 1D SPTs"]
    W9["W9: QRF, Asymmetry & Eastin-Knill"]
    W10["W10: Quantum Doubles D(G) & Topo QEC"]

    W11["W11: Dynamical Lie Algebras & Barren Plateaus"]
    W12["W12: Higher-D SPTs, Anomalies & MBQC"]
    W13["W13: Symmetry-Resolved EE, Scars & Commutants"]
    W14["W14: Higher-Form & Non-Invertible Symmetries"]

    W1 --> W5
    W1 --> W6
    W1 --> W8
    W2 --> W4
    W2 --> W6
    W2 --> W10
    W3 --> W4
    W3 --> W8
    W3 --> W9
    W3 --> W11
    W4 --> W7
    W5 --> W9
    W5 --> W10
    W7 --> W13
    W8 --> W12
    W9 --> W11
    W10 --> W12
    W10 --> W14
    W12 --> W14
    W13 --> W14
```

---

## Part I: Foundational Toolkit (Weeks 1–5 · Organizer-Led Lectures)

### Week 1 (2027-02-26) — Symmetries in Quantum Mechanics: Wigner's Theorem, Projective Representations & $H^2(G, U(1))$
- **Track:** Foundations / Bridge
- **Mathematical Machinery:** Wigner's theorem (unitary vs. anti-unitary operators); projective representations $U(g)U(h) = \omega(g,h) U(gh)$; 2-cocycles, coboundaries, and the Schur multiplier $H^2(G, U(1))$; central extensions; Kramers degeneracy for $\mathbb{Z}_2^T$.
- **Physics Applications:** Spin-$1/2$ from the $SU(2)$ double cover of $SO(3)$; magnetic translation group in Landau levels; preview of how $H^2(\mathbb{Z}_2 \times \mathbb{Z}_2, U(1)) = \mathbb{Z}_2$ underpins both the Pauli group and 1D SPT edge modes.
- **Core Readings:** Weinberg, *The Quantum Theory of Fields* Vol. 1 (Ch. 2); Georgi, *Lie Algebras in Particle Physics* (Ch. 1); Tinkham, *Group Theory and Quantum Mechanics* (Ch. 1–3).

### Week 2 (2027-03-05) — Finite Groups, Character Theory, Induced Representations & Non-Abelian Quantum Fourier Transform
- **Track:** Foundations / Bridge
- **Mathematical Machinery:** Complete reducibility (Maschke), Schur's Lemma, Great Orthogonality Theorem, character tables, irrep projectors, regular representation, induced representations and Frobenius reciprocity, group Fourier transform over non-Abelian finite groups.
- **Physics Applications:** Symmetry-adapted block diagonalization of lattice Hamiltonians; selection rules and symmetry-breaking splitting; Quantum Fourier Transform over finite groups and the Hidden Subgroup Problem (Abelian vs. non-Abelian barriers).
- **Core Readings:** Serre, *Linear Representations of Finite Groups* (Part I); Dresselhaus, Dresselhaus & Jorio (Ch. 1–4); Childs & van Dam, *Rev. Mod. Phys.* 82, 1 (2010).

### Week 3 (2027-03-12) — Compact Lie Groups, Weights, Young Tableaux & Decoherence-Free Subsystems
- **Track:** Foundations / Bridge
- **Mathematical Machinery:** Compact Lie groups and algebras ($\mathfrak{su}(N)$, $\mathfrak{so}(N)$), exponential map, roots and weights, highest-weight irreps, Casimir invariants, Young tableaux for $SU(N)$ tensor products, Wigner–Eckart theorem, $3j/6j$ recoupling symbols.
- **Physics Applications:** $SU(2)$ and $SU(N)$ quantum spin chains; collective-noise commutants and Decoherence-Free Subspaces/Subsystems (DFS); angular momentum recoupling in symmetric tensor networks.
- **Core Readings:** Zee, *Group Theory in a Nutshell for Physicists* (Parts IV–V); Fulton & Harris, *Representation Theory*; Lidar & Whaley (2003) on DFS.

### Week 4 (2027-03-19) — Schur–Weyl Duality: $S_n$ Meets $U(d)$, Symmetric Subspaces & the Quantum Schur Transform
- **Track:** Bridge (QI + QMB)
- **Mathematical Machinery:** Double-commutant theorem for $S_n$ and $U(d)$ on $(\mathbb{C}^d)^{\otimes n}$; decomposition $(\mathbb{C}^d)^{\otimes n} \cong \bigoplus_{\lambda \vdash n} \mathcal{Q}_\lambda \otimes \mathcal{P}_\lambda$; Young symmetrizers; geometry of the symmetric subspace; efficient quantum Schur transform circuits.
- **Physics Applications:** Optimal spectrum estimation and quantum state tomography; quantum de Finetti theorems and mean-field limits; permutation-invariant codes and $SU(d)$-symmetric many-body states.
- **Core Readings:** Harrow, *MIT PhD Thesis* (2005); Bacon, Chuang & Harrow, *Phys. Rev. Lett.* 97, 170502 (2006); Harrow, *The Church of the Symmetric Subspace* (2013).

### Week 5 (2027-03-26) — Pauli, Clifford & Symplectic Groups: Stabilizer Formalism and Quantum Error Correction
- **Track:** Quantum Information
- **Mathematical Machinery:** $n$-qubit Pauli group $\mathcal{P}_n$ as a central extension of $\mathbb{F}_2^{2n}$ equipped with a symplectic form; Clifford group $\mathcal{C}_n = N_{U(2^n)}(\mathcal{P}_n)$ and $\mathcal{C}_n / \mathcal{P}_n \cong \mathrm{Sp}(2n, \mathbb{F}_2)$; isotropic subgroups and $[[n, k, d]]$ stabilizer/CSS codes; Clifford hierarchy.
- **Physics Applications:** Gottesman–Knill classical simulation theorem; transversal Clifford gates; multiqubit Clifford unitary 3-design property; stabilizer Hamiltonians (cluster states & toric code).
- **Core Readings:** Gottesman, *Caltech PhD Thesis* (1997); Nielsen & Chuang (Ch. 10); Zhu, *Phys. Rev. A* 96, 062336 (2017).

---

## Part II: Core Applications & Bridges (Weeks 6–10 · Hybrid Mini-Lecture + Paper Walkthrough)

### Week 6 (2027-04-02) — Space Groups, Magnetic Groups & Topological Quantum Chemistry
- **Track:** Quantum Many-Body
- **Mathematical Machinery:** Symmorphic vs. non-symmorphic space groups; little co-groups and star of $\mathbf{k}$; corepresentations of magnetic (Shubnikov) groups; Elementary Band Representations (EBRs) induced from Wyckoff positions; compatibility relations & symmetry indicators.
- **Physics Applications:** Diagnosing topological insulators, obstructed atomic limits, and fragile topology; Lieb–Schultz–Mattis (LSM) ingappability constraints from projective space-group symmetries; spin groups and altermagnetism.
- **Core Readings:** Bradley & Cracknell (reference); Bradlyn et al., *Nature* 547, 298 (2017); Po, Vishwanath & Watanabe, *Nat. Commun.* 8, 50 (2017).

### Week 7 (2027-04-09) — Haar Randomness, Unitary $t$-Designs & Weingarten Calculus
- **Track:** Bridge (QI + QMB)
- **Mathematical Machinery:** Haar measure on $U(d)$; $t$-fold twirling channels $\Phi^{(t)}(O)$; Schur–Weyl commutant on $t$ replicas; Gram matrix inversion and Weingarten functions $\mathrm{Wg}(\sigma, d)$; exact and approximate unitary $t$-designs.
- **Physics Applications:** Classical shadow tomography and randomized benchmarking; mapping 1+1D random unitary circuits to classical $S_t$ statistical mechanics models; entanglement dynamics, Page curves, and measurement-induced phase transitions.
- **Core Readings:** Mele, *Quantum* 8, 1340 (2024); Collins, Matsumoto & Novak, *Notices AMS* 69, 734 (2022); Fisher, Khemani, Nahum & Vijay, *Annu. Rev. Condens. Matter Phys.* 14, 335 (2023).

### Week 8 (2027-04-16) — Symmetric Tensor Networks & 1D Symmetry-Protected Topological (SPT) Phases
- **Track:** Quantum Many-Body
- **Mathematical Machinery:** Symmetric tensors decomposed into degeneracy and structural (Clebsch–Gordan) blocks; injective Matrix Product States (MPS) and the fundamental theorem of MPS; virtual bond projective representations $V_g V_h = \omega(g,h) V_{gh}$; cohomology classification $H^2(G, U(1))$.
- **Physics Applications:** Haldane phase of the spin-1 AKLT and Heisenberg chains; protected edge zero modes and entanglement spectrum degeneracy; algorithmic speedups in $U(1)$- and $SU(2)$-symmetric DMRG/TEBD.
- **Core Readings:** Pollmann, Turner, Berg & Oshikawa, *Phys. Rev. B* 81, 064439 (2010); Chen, Gu & Wen, *Phys. Rev. B* 83, 035107 (2011); Singh, Pfeifer & Vidal, *Phys. Rev. A* 82, 050301(R) (2010).

### Week 9 (2027-04-23) — Quantum Reference Frames, Resource Theory of Asymmetry & Covariant QEC (Eastin–Knill)
- **Track:** Quantum Information
- **Mathematical Machinery:** $G$-covariant channels and group twirling; Lie-group structure of transversal logical operators; modes of asymmetry and quantum Fisher / skew information monotones; approximate QEC bounds under continuous symmetry.
- **Physics Applications:** The Eastin–Knill no-go theorem (no exact universal transversal gate set); approximate covariant QEC codes and holographic AdS/CFT bulk symmetries; quantum clocks, superselection rules, and symmetry constraints in quantum thermodynamics.
- **Core Readings:** Eastin & Knill, *Phys. Rev. Lett.* 102, 110502 (2009); Faist et al., *Phys. Rev. X* 10, 041018 (2020); Bartlett, Rudolph & Spekkens, *Rev. Mod. Phys.* 79, 555 (2007).

### Week 10 (2027-04-30) — Discrete Gauge Theories, Kitaev Quantum Doubles $D(G)$ & Topological Error Correction
- **Track:** Bridge (QMB + QI)
- **Mathematical Machinery:** Gauging a finite symmetry $G$ on a 2D lattice; Drinfeld / Kitaev quantum double $D(G)$; dyonic excitations labeled by $(C, \pi)$ (conjugacy class + centralizer irrep); ribbon operators, fusion rules, and modular $S, T$ matrices.
- **Physics Applications:** Abelian ($\mathbb{Z}_2$ toric code) vs. non-Abelian ($S_3, D_4$) topological order; anyon braiding and topological quantum computation; constant-depth preparation of solvable non-Abelian topological order via adaptive measurement and feedforward.
- **Core Readings:** Kitaev, *Ann. Phys.* 303, 2 (2003); Preskill, *Lecture Notes on Topological Quantum Computation*; Tantivasadakarn, Vishwanath & Verresen, *PRX Quantum* 4, 020339 (2023).

---

## Part III: Research Frontiers (Weeks 11–14 · Participant-Led Paper Talks)

### Week 11 (2027-05-07) — Dynamical Lie Algebras, Equivariant QML, Controllability & Barren Plateaus
- **Track:** Quantum Information
- **Mathematical Machinery:** Dynamical Lie algebra $\mathfrak{g} = \langle i H_k \rangle_{\mathrm{Lie}}$; semisimple/reductive decomposition and $\mathfrak{g}$-purity; $G$-equivariant parameterized quantum gates; local vs. global symmetric unitary Lie groups.
- **Physics Applications:** Unified Lie-algebraic variance scaling for barren plateaus; classical $\mathfrak{g}$-sim vs. quantum expressibility trade-offs; Marvian's no-go theorem on local symmetric controllability.
- **Core Readings:** Ragone et al., *Nat. Commun.* 15, 7172 (2024); Meyer et al., *PRX Quantum* 4, 010328 (2023); Marvian, *Nat. Phys.* 18, 283 (2022).

### Week 12 (2027-05-14) — Higher-D SPT Phases, Group Cohomology $H^{d+1}(G, U(1))$, 't Hooft Anomalies & Computational Power
- **Track:** Quantum Many-Body / QI
- **Mathematical Machinery:** Group cohomology $H^{d+1}(G, U(1))$ and fixed-point cocycle wavefunctions; non-on-site anomalous boundary symmetries ('t Hooft anomalies); finite-depth local unitaries (FDLUs) and quantum cellular automata (QCA); overview of cobordisms for fermionic SPTs.
- **Physics Applications:** 2D/3D bosonic SPTs; SPT-protected transversal non-Clifford logical gates (e.g., CCZ); computationally universal SPT phases for Measurement-Based Quantum Computation (MBQC).
- **Core Readings:** Chen, Gu, Liu & Wen, *Phys. Rev. B* 87, 155114 (2013); Else & Nayak, *Phys. Rev. B* 90, 235137 (2014); Raussendorf et al., *Phys. Rev. Lett.* 122, 090501 (2019).

### Week 13 (2027-05-21) — Symmetry-Resolved Entanglement, Quantum Many-Body Scars & Commutant Algebras
- **Track:** Bridge (QMB + QI)
- **Mathematical Machinery:** Charged moments and Fourier-decomposed Rényi entropies; entanglement asymmetry (relative entropy to the $G$-twirled density matrix); bond algebras and commutants $\mathcal{C} = \mathrm{Comm}(\{H_\alpha\})$; restricted spectrum-generating algebras (RSGAs).
- **Physics Applications:** Entanglement equipartition and the quantum Mpemba effect; weak ergodicity breaking via quantum many-body scars; strong and weak Hilbert space fragmentation beyond ordinary symmetry groups.
- **Core Readings:** Goldstein & Sela, *Phys. Rev. Lett.* 120, 200602 (2018); Ares, Murciano & Calabrese, *Nat. Commun.* 14, 2036 (2023); Moudgalya & Motrunich, *Phys. Rev. X* 12, 011050 (2022).

### Week 14 (2027-05-28) — Beyond Groups: Higher-Form & Non-Invertible (Categorical) Symmetries + Wrap-Up
- **Track:** Frontier Synthesis
- **Mathematical Machinery:** Higher-form ($p$-form) symmetries acting on codimension-$p$ submanifolds; fusion categories and non-invertible fusion rules (Ising / Tambara–Yamagami, Fibonacci); lattice MPO realizations; Symmetry TFT (SymTFT) overview.
- **Physics Applications:** Topological order and stabilizer codes as spontaneously broken 1-form symmetries; lattice Kramers–Wannier non-invertible duality in spin chains; open directions connecting generalized symmetries, quantum codes, and many-body dynamics.
- **Core Readings:** McGreevy, *Annu. Rev. Condens. Matter Phys.* 14, 57 (2023); Gaiotto, Kapustin, Seiberg & Willett, *JHEP* 02, 172 (2015); Shao, *What's Done Cannot Be Undone: TASI Lectures on Non-Invertible Symmetries* (2023).
