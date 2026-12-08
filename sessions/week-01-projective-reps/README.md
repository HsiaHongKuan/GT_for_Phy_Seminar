# Week 01: Symmetries in Quantum Mechanics: Wigner's Theorem, Projective Representations & H^2(G, U(1))

- **Date & Time:** 2027-02-26 (Friday), 14:00–15:30 (UTC+8)
- **Part:** Part I: Foundational Toolkit
- **Track:** Foundations / Bridge
- **Format:** Foundational Lecture
- **Speaker:** Organizer

---

## Overview

Unitary and anti-unitary symmetry actions (Wigner's theorem), projective representations, 2-cocycles and the Schur multiplier H^2(G, U(1)), central extensions, Kramers degeneracy, and why projective representations unify spin-1/2, magnetic translations, SPT edge modes, and Pauli groups.

## Key Mathematical Machinery

- Wigner's theorem (unitary vs. anti-unitary operators)
- Projective representations & 2-cocycles omega(g, h)
- Central extensions & second group cohomology H^2(G, U(1))
- Time-reversal symmetry & Kramers theorem

## Physics Applications (Quantum Many-Body & Quantum Information)

- SU(2) double cover of SO(3) and spin-1/2 particles
- Magnetic translation group in Landau levels
- Preview: Pauli group as central extension & 1D SPT boundary modes

## Guiding Discussion Questions

1. Why does ray invariance in Hilbert space force projective representations rather than ordinary linear representations?
2. How do distinct cohomology classes in H^2(Z_2 x Z_2, U(1)) distinguish a trivial spin-0 state from a spin-1/2 projective doublet?
3. What changes mathematically when a symmetry is anti-unitary (e.g., time reversal Z_2^T)?

## Warm-Up Exercises (15-min Discussion)

1. **Cocycle invariance for $\mathbb{Z}_2 \times \mathbb{Z}_2$:** Let $G = \mathbb{Z}_2 \times \mathbb{Z}_2 = \{1, a, b, ab\}$. Show that for any projective representation $U(g)U(h) = \omega(g, h) U(gh)$, the ratio $\chi = \omega(a, b) / \omega(b, a)$ is invariant under rephasing $U(g) \mapsto \beta(g) U(g)$ and can only take values $\pm 1$. Identify $\chi = -1$ with the single-qubit Pauli matrices $\{I, X, Z, Y\}$.
2. **No 1D projective reps for nontrivial classes:** Prove that if $\omega(a, b) / \omega(b, a) = -1$ for commuting elements $a, b \in G$, then every irreducible projective representation in that cohomology class has dimension $\ge 2$. (This is the exact mechanism behind protected edge degeneracies in 1D SPT phases!)
3. **Kramers degeneracy:** Let $\mathcal{T}$ be an anti-unitary operator with $\mathcal{T}^2 = -I$. Prove that $\langle \psi | \mathcal{T} \psi \rangle = 0$ for every state $|\psi\rangle$, so every energy eigenstate of a $\mathcal{T}$-invariant Hamiltonian is at least doubly degenerate.

## Core Readings

- S. Weinberg, The Quantum Theory of Fields, Vol. 1, Ch. 2 (Symmetries & Projective Representations)
- H. Georgi, Lie Algebras in Particle Physics, Ch. 1
- M. Tinkham, Group Theory and Quantum Mechanics, Ch. 1-3

## Session Materials

- **Slides:** *(upload `slides.pdf` here)*
- **Notes:** *(upload `notes.tex` / `notes.pdf` or `notes.md` here — see [`../_template/notes-template.tex`](../_template/notes-template.tex))*
- **Code / Notebooks:** *(optional `code/` directory)*
