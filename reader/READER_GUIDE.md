# Unified Seminar Reading Packet Guide (Spring 2027)

<!-- Auto-generated from reader/manifest.json by scripts/build_reader_packet.py -->

This directory defines a reproducible **unified seminar reading packet** that slices the exact relevant sections from 17 open-access arXiv tutorials/reviews and stitches them together with:

- A **Cover Page & Attribution Sheet**
- A **Unified Notation & Convention Dictionary** reconciling quantum-information and quantum-many-body symbols
- **14 Per-Week Bridge Notes** (connecting each week to the seminar arc, translating notation, highlighting target theorems/equations, and listing discussion questions)
- **Normalized US Letter pages** with running source attribution headers, continuous packet page numbers, and clickable PDF bookmarks
- **Standalone weekly handout PDFs** (`reader/output/weekly/week-01.pdf` .. `week-14.pdf`)

> **Why PDFs aren't committed to Git:** Source arXiv PDFs (`reader/source_pdfs/`) and assembled outputs (`reader/output/`) are gitignored to avoid binary bloat and respect arXiv licenses. Anyone can regenerate the exact same packet locally in two commands.

---

## Build Locally

Requirements: Python 3 with PyMuPDF (`pip install pymupdf`) and `pdflatex`.

```bash
python3 scripts/download_sources.py
python3 scripts/build_reader_packet.py
```

Outputs (`225` pages total in the combined reader):
- `reader/output/Modern_Group_Theory_Seminar_Reader_Spring_2027.pdf`
- `reader/output/weekly/week-01.pdf` through `week-14.pdf`

---

## Exact Section & Page Cuts (Weeks 1–14)

| Wk | Date | Topic | Excerpted ArXiv Sections (Original PDF Pages) | Packet Pages |
| :-: | :--- | :--- | :--- | :---: |
| 01 | 2027-02-26 | Symmetries in QM: Projective Representations & H^2(G, U(1)) | Ragone et al. (2022) ([arXiv:2210.07980](https://arxiv.org/abs/2210.07980)) pp. 6–10 (*Sec. V–VI.A–B: Symmetries, Groups & Representations*)<br>Zeng, Chen, Zhou & Wen (2015) ([arXiv:1508.02595](https://arxiv.org/abs/1508.02595)) pp. 295–305 (*Sec. 10.2.2–10.2.3: Projective Reps, H^2(G,U(1)) & Time Reversal*) | 4–20 |
| 02 | 2027-03-05 | Finite Groups, Characters, Reducibility & Schur's Lemma | Ragone et al. (2022) ([arXiv:2210.07980](https://arxiv.org/abs/2210.07980)) pp. 10–14 (*Sec. VI.B: Reducibility, Tensor Products & Dual Reps*)<br>Ragone et al. (2022) ([arXiv:2210.07980](https://arxiv.org/abs/2210.07980)) pp. 19–24 (*Sec. VI.D: Schur's Lemma, Characters & Isotypic Decomposition*) | 21–32 |
| 03 | 2027-03-12 | Compact Lie Groups, Lie Algebras & Commutant Algebras (DFS) | Ragone et al. (2022) ([arXiv:2210.07980](https://arxiv.org/abs/2210.07980)) pp. 14–19 (*Sec. VI.C: Lie Groups and Lie Algebras*)<br>Ragone et al. (2022) ([arXiv:2210.07980](https://arxiv.org/abs/2210.07980)) pp. 27–30 (*Sec. VII.C: Commutants and Block-Diagonal Structure*) | 33–43 |
| 04 | 2027-03-19 | Schur–Weyl Duality & the Symmetric Subspace | Ragone et al. (2022) ([arXiv:2210.07980](https://arxiv.org/abs/2210.07980)) pp. 30–31 (*Sec. VII.D: Schur–Weyl Duality Overview*)<br>Harrow (2013) ([arXiv:1308.6595](https://arxiv.org/abs/1308.6595)) pp. 2–12 (*Sec. 1–2: Symmetric Subspace, Estimation, Cloning & de Finetti*) | 44–57 |
| 05 | 2027-03-26 | Pauli, Clifford & Symplectic Groups: Stabilizer QEC | Gottesman (2009) ([arXiv:0904.2557](https://arxiv.org/abs/0904.2557)) pp. 8–16 (*Sec. 2.3 & 3.1–3.5: Stabilizer Codes, Logical Paulis & Clifford Group*)<br>Gottesman (2009) ([arXiv:0904.2557](https://arxiv.org/abs/0904.2557)) pp. 22–23 (*Sec. 4.3: Transversal Gates*) | 58–69 |
| 06 | 2027-04-02 | Space Groups, Magnetic Groups & Topological Quantum Chemistry | Cano & Bradlyn (2020) ([arXiv:2006.04890](https://arxiv.org/abs/2006.04890)) pp. 3–17 (*Sec. 2–5.2: Crystal Symmetry, EBRs, Compatibility & Symmetry Indicators*) | 70–85 |
| 07 | 2027-04-09 | Haar Randomness, Unitary t-Designs & Weingarten Calculus | Mele (2024) ([arXiv:2307.08956](https://arxiv.org/abs/2307.08956)) pp. 3–10 (*Sec. 3: Haar Measure, Moment Operators & Weingarten Calculus*)<br>Mele (2024) ([arXiv:2307.08956](https://arxiv.org/abs/2307.08956)) pp. 23–27 (*Sec. 7: Unitary t-Designs*)<br>Mele (2024) ([arXiv:2307.08956](https://arxiv.org/abs/2307.08956)) pp. 40–43 (*Sec. 9.4: Classical Shadow Tomography*)<br>Fisher et al. (2022) ([arXiv:2207.14280](https://arxiv.org/abs/2207.14280)) pp. 12–19 (*Sec. 2.6 & 3.1: Quantum-Classical Mapping & Entanglement Membrane*) | 86–111 |
| 08 | 2027-04-16 | Symmetric Tensor Networks & 1D SPT Phases | Zeng, Chen, Zhou & Wen (2015) ([arXiv:1508.02595](https://arxiv.org/abs/1508.02595)) pp. 292–295 (*Sec. 10.2.1: 1D SPT Motivating Examples (AKLT / Haldane Chain)*)<br>Cirac et al. (2021) ([arXiv:2011.12127](https://arxiv.org/abs/2011.12127)) pp. 30–36 (*Sec. III.A.1–3: Symmetric MPS, 1D SPTs, Edge Modes & LSM*) | 112–123 |
| 09 | 2027-04-23 | Quantum Reference Frames, Asymmetry & Covariant QEC (Eastin–Knill) | Bartlett, Rudolph & Spekkens (2007) ([arXiv:quant-ph/0610030](https://arxiv.org/abs/quant-ph/0610030)) pp. 4–9 (*Sec. II: Reference Frames, Superselection Rules & G-Twirling*)<br>Faist et al. (2020) ([arXiv:1902.07714](https://arxiv.org/abs/1902.07714)) pp. 3–9 (*Summary, Setup & Covariant Code Inaccuracy Bounds*)<br>Faist et al. (2020) ([arXiv:1902.07714](https://arxiv.org/abs/1902.07714)) pp. 14–16 (*Approximate Eastin–Knill Theorem*) | 124–140 |
| 10 | 2027-04-30 | Discrete Gauge Theories, Kitaev Quantum Doubles D(G) & Topological QEC | Kitaev (2003) ([arXiv:quant-ph/9707021](https://arxiv.org/abs/quant-ph/9707021)) pp. 2–7 (*Sec. 1–2: Toric Code Stabilizer Hamiltonian & Abelian Anyons*)<br>Kitaev (2003) ([arXiv:quant-ph/9707021](https://arxiv.org/abs/quant-ph/9707021)) pp. 10–15 (*Sec. 4–5: Quantum Double Model D(G) & Algebraic Structure*)<br>Kitaev (2003) ([arXiv:quant-ph/9707021](https://arxiv.org/abs/quant-ph/9707021)) pp. 23–25 (*Sec. 6: Topological Ribbon Operators, Braiding & Fusion*) | 141–156 |
| 11 | 2027-05-07 | Dynamical Lie Algebras, Equivariant QML & Barren Plateaus | Ragone et al. (2024) ([arXiv:2309.09342](https://arxiv.org/abs/2309.09342)) pp. 1–10 (*Main Text & Methods: Lie-Algebraic Theory of Barren Plateaus*)<br>Ragone et al. (2022) ([arXiv:2210.07980](https://arxiv.org/abs/2210.07980)) pp. 31–32 (*Sec. VII.E: Equivariant Quantum Neural Networks*) | 157–169 |
| 12 | 2027-05-14 | Higher-D SPT Phases, Group Cohomology H^{d+1}(G, U(1)) & 't Hooft Anomalies | Senthil (2015) ([arXiv:1405.4015](https://arxiv.org/abs/1405.4015)) pp. 7–13 (*Sec. III: Bosonic SPT Phases in d = 2*)<br>Zeng, Chen, Zhou & Wen (2015) ([arXiv:1508.02595](https://arxiv.org/abs/1508.02595)) pp. 323–328 (*Sec. 10.4.2: The 2D CZX Model & Boundary Anomaly*)<br>Zeng, Chen, Zhou & Wen (2015) ([arXiv:1508.02595](https://arxiv.org/abs/1508.02595)) pp. 335–338 (*Sec. 10.5: General Group Cohomology Construction H^{d+1}(G, U(1))*) | 170–187 |
| 13 | 2027-05-21 | Symmetry-Resolved Entanglement, Scars & Commutant Algebras | Ares, Murciano & Calabrese (2023) ([arXiv:2207.14693](https://arxiv.org/abs/2207.14693)) pp. 1–6 (*Main Text: Entanglement Asymmetry & Quantum Mpemba Effect*)<br>Moudgalya, Regnault & Bernevig (2022) ([arXiv:2109.00548](https://arxiv.org/abs/2109.00548)) pp. 13–17 (*Sec. 3.1: Towers of QMBS & Spectrum-Generating Algebras*)<br>Moudgalya, Regnault & Bernevig (2022) ([arXiv:2109.00548](https://arxiv.org/abs/2109.00548)) pp. 35–40 (*Sec. 6.1–6.2: Hilbert Space Fragmentation & Krylov Subspaces*) | 188–205 |
| 14 | 2027-05-28 | Beyond Groups: Higher-Form & Non-Invertible (Categorical) Symmetries | McGreevy (2023) ([arXiv:2204.03045](https://arxiv.org/abs/2204.03045)) pp. 5–12 (*Higher-Form Symmetries & Topological Order as SSB*)<br>McGreevy (2023) ([arXiv:2204.03045](https://arxiv.org/abs/2204.03045)) pp. 21–24 (*Categorical / Non-Invertible Symmetries Overview*)<br>Shao (2023) ([arXiv:2308.00747](https://arxiv.org/abs/2308.00747)) pp. 28–34 (*Sec. 3.3: Non-Invertible Kramers–Wannier Symmetry on the Ising Lattice*) | 206–225 |
