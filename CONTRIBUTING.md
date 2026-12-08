# Contributing & Speaker Guidelines

Thank you for participating in the **Modern Group Theory in Physics Seminar (Spring 2027)**! This repository serves as our living syllabus, calendar, and collaborative archive of lecture notes, slides, and paper discussions.

---

## 1. Signing Up as a Speaker or Discussant

- **Part II (Weeks 6–10 — Discussant):** You lead the 35-minute guided walkthrough of one primary paper following the organizer's 45-minute core lecture.
- **Part III (Weeks 11–14 — Paper Talk Speaker):** You choose 1–2 closely connected papers on that week's frontier theme (or propose a closely related recent paper) and lead a 55-minute talk + 25-minute discussion.

To claim a slot:
1. Copy [`templates/paper-talk-proposal.md`](templates/paper-talk-proposal.md) and open a GitHub Issue (or send it to the organizer) at least **2 weeks before** your target date.
2. Once confirmed, update your name and chosen papers in [`calendar/schedule.json`](calendar/schedule.json) and the corresponding `sessions/week-XX-.../README.md`, then regenerate the calendar files:

```bash
python3 scripts/generate_calendar.py
```

---

## 2. Guidelines for an Effective Seminar Talk

Because our audience bridges **quantum many-body physics** and **quantum information**, please aim for:

1. **Concrete algebraic setup first (10–15 min):** Define the symmetry group/algebra, Hilbert space action, and key theorem without assuming subfield jargon.
2. **One worked minimal example:** E.g., $n=2$ qubits, $G = \mathbb{Z}_2 \times \mathbb{Z}_2$ or $S_3$, or a spin-1 AKLT bond—worked out explicitly on the board or slides!
3. **Bridge across subfields:** Spend 5 minutes highlighting how the paper's group-theoretic idea connects to the other track (e.g., how an SPT cocycle produces a transversal logical gate, or how Weingarten calculus maps random circuits to statistical mechanics).
4. **Open questions:** End with 2–3 concrete open problems or conceptual tensions to spark the 25-minute discussion.

---

## 3. Sharing Slides & Scribe Notes

Place all materials inside the relevant weekly directory, e.g. `sessions/week-07-haar-weingarten/`:

- `slides.pdf` — Talk slides (please keep PDFs reasonably sized, ideally `< 10 MB`).
- `notes.tex` / `notes.pdf` or `notes.md` — Blackboard or scribe notes. A clean LaTeX starter template is available at [`sessions/_template/notes-template.tex`](sessions/_template/notes-template.tex).
- `code/` — Optional Jupyter notebooks or Python scripts (e.g., computing character tables, Weingarten matrices, or symmetric MPS contractions).

### Pull Request Checklist
- [ ] Files are placed in the correct `sessions/week-XX-.../` folder.
- [ ] No LaTeX build artifacts (`.aux`, `.log`, `.synctex.gz`, etc.) are committed (covered by `.gitignore`).
- [ ] Links to your slides/notes are added to that week's `README.md`.
- [ ] If schedule metadata changed (`calendar/schedule.json`), `python3 scripts/generate_calendar.py` was run so `calendar/CALENDAR.md` and `calendar/seminar-spring-2027.ics` stay in sync.
