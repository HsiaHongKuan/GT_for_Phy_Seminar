# Week 08: Symmetric Tensor Networks & 1D Symmetry-Protected Topological (SPT) Phases

- **Date & Time:** 2027-04-16 (Friday), 14:00–15:30 (UTC+8)
- **Part:** Part II: Core Applications & Bridges
- **Track:** Quantum Many-Body
- **Format:** Hybrid (Mini-Lecture + Paper Walkthrough)
- **Speaker:** Organizer + Discussant

---

## Overview

Encoding Abelian and non-Abelian global symmetries directly into Matrix Product States (MPS) via Wigner-Eckart decomposition, the fundamental theorem of MPS, projective symmetry actions on virtual bonds, and the H^2(G, U(1)) classification of 1D gapped symmetric phases.

## Key Mathematical Machinery

- G-invariant tensors: decomposition into degeneracy and Clebsch-Gordan structural tensors
- Injective MPS and the fundamental theorem of MPS
- Virtual bond projective representation V_g V_h = omega(g, h) V_{gh}
- Cohomology invariants and entanglement spectrum degeneracy

## Physics Applications (Quantum Many-Body & Quantum Information)

- Haldane phase of the spin-1 AKLT and Heisenberg chains
- Protected fractionalized edge modes and string order parameters
- Block-sparse speedups in U(1)- and SU(2)-symmetric DMRG/TEBD algorithms

## Guiding Discussion Questions

1. Why must the entanglement spectrum of a 1D SPT ground state exhibit exact degeneracies protected by the projective class [omega] in H^2(G, U(1))?
2. How does separating degeneracy tensors from Clebsch-Gordan structural tensors reduce both memory and contraction cost in SU(2)-symmetric MPS?
3. What happens to the classification when time-reversal or reflection symmetry is included?

## Core Readings

- F. Pollmann, A. M. Turner, E. Berg & M. Oshikawa, Entanglement spectrum of a topological phase in one dimension, Phys. Rev. B 81, 064439 (2010)
- X. Chen, Z.-C. Gu & X.-G. Wen, Classification of gapped symmetric phases in one-dimensional spin systems, Phys. Rev. B 83, 035107 (2011)
- S. Singh, R. N. C. Pfeifer & G. Vidal, Tensor network decompositions in the presence of a global symmetry, Phys. Rev. A 82, 050301(R) (2010)

## Session Materials

- **Slides:** *(upload `slides.pdf` here)*
- **Notes:** *(upload `notes.tex` / `notes.pdf` or `notes.md` here — see [`../_template/notes-template.tex`](../_template/notes-template.tex))*
- **Code / Notebooks:** *(optional `code/` directory)*
