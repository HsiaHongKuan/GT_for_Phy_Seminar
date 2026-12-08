#!/usr/bin/env python3
"""Assemble the unified Modern Group Theory in Physics Seminar Reading Packet
by slicing verified page ranges from local arXiv PDFs and weaving them together
with LaTeX-typeset frontmatter, a unified notation dictionary, per-week narrative
bridge pages, normalized US Letter geometry, running headers, continuous page
numbering, and clickable PDF bookmarks.

Usage:
    python3 scripts/download_sources.py
    python3 scripts/build_reader_packet.py
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import fitz  # PyMuPDF

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "reader" / "manifest.json"
SCHEDULE_PATH = REPO_ROOT / "calendar" / "schedule.json"
SOURCE_DIR = REPO_ROOT / "reader" / "source_pdfs"
BUILD_DIR = REPO_ROOT / "reader" / "build"
OUTPUT_DIR = REPO_ROOT / "reader" / "output"
WEEKLY_DIR = OUTPUT_DIR / "weekly"
COMBINED_PDF = OUTPUT_DIR / "Modern_Group_Theory_Seminar_Reader_Spring_2027.pdf"
GUIDE_MD = REPO_ROOT / "reader" / "READER_GUIDE.md"

LETTER_W, LETTER_H = 612.0, 792.0
CONTENT_RECT = fitz.Rect(18.0, 32.0, LETTER_W - 18.0, LETTER_H - 26.0)
HEADER_COLOR = (0.32, 0.36, 0.44)
RULE_COLOR = (0.78, 0.81, 0.86)


def find_pdflatex() -> str:
    for candidate in ("/Library/TeX/texbin/pdflatex", "pdflatex"):
        if os.path.sep in candidate:
            if Path(candidate).exists():
                return candidate
        else:
            return candidate
    raise RuntimeError("pdflatex not found on PATH or /Library/TeX/texbin/pdflatex")


def tex_escape_plain(text: str) -> str:
    """Escape LaTeX special chars in plain text (no intentional LaTeX commands)."""
    replacements = [
        ("\\", r"\textbackslash{}"),
        ("&", r"\&"),
        ("%", r"\%"),
        ("$", r"\$"),
        ("#", r"\#"),
        ("_", r"\_"),
        ("{", r"\{"),
        ("}", r"\}"),
        ("~", r"\textasciitilde{}"),
        ("^", r"\textasciicircum{}"),
        ("–", "--"),
        ("—", "---"),
        ("·", r"$\cdot$"),
        ("↔", r"$\leftrightarrow$"),
        ("→", r"$\to$"),
    ]
    out = text
    for k, v in replacements:
        out = out.replace(k, v)
    return out


def tex_escape_mixed(text: str) -> str:
    """Escape plain-text specials outside $...$ math spans while keeping math intact."""
    parts = re.split(r"(\$[^$]+\$)", text)
    escaped: list[str] = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            escaped.append(part)
        else:
            p = (
                part.replace("&", r"\&")
                .replace("%", r"\%")
                .replace("#", r"\#")
                .replace("–", "--")
                .replace("—", "---")
                .replace("·", r"$\cdot$")
                .replace("é", r"\'{e}")
            )
            escaped.append(p)
    return "".join(escaped)


def tex_escape_question(q: str) -> str:
    """Format plain-text math tokens cleanly into LaTeX before escaping."""
    replacements = [
        ("H^2(Z_2 x Z_2, U(1))", r"$H^2(\mathbb{Z}_2 \times \mathbb{Z}_2, U(1))$"),
        ("H^{d+1}(G, U(1))", r"$H^{d+1}(G, U(1))$"),
        ("H^2(G, U(1))", r"$H^2(G, U(1))$"),
        ("H^2(G,U(1))", r"$H^2(G, U(1))$"),
        ("H^3(G, U(1))", r"$H^3(G, U(1))$"),
        ("Z_2^T", r"$\mathbb{Z}_2^T$"),
        ("Z_2", r"$\mathbb{Z}_2$"),
        ("F_2^{2n}", r"$\mathbb{F}_2^{2n}$"),
        ("F_2", r"$\mathbb{F}_2$"),
        ("rho^{otimes n}", r"$\rho^{\otimes n}$"),
        ("[omega]", r"$[\omega]$"),
        ("S_n", r"$S_n$"),
        ("S_t", r"$S_t$"),
        ("S_3", r"$S_3$"),
        ("D(G)", r"$D(G)$"),
        ("SU(N)", r"$SU(N)$"),
        ("SU(2)", r"$SU(2)$"),
        ("U(1)", r"$U(1)$"),
        ("t-Designs", r"$t$-Designs"),
        ("d = 2", r"$d = 2$"),
    ]
    # Protect math spans with placeholders, escape remaining plain text, restore math
    placeholders: list[tuple[str, str]] = []
    tmp = q
    for idx, (src, math_tex) in enumerate(replacements):
        if src in tmp:
            token = f"@@MATH{idx}@@"
            tmp = tmp.replace(src, token)
            placeholders.append((token, math_tex))
    tmp = tex_escape_plain(tmp)
    for token, math_tex in placeholders:
        tmp = tmp.replace(token, math_tex)
    return tmp


def build_frontmatter_tex(manifest: dict, toc_rows: list[dict]) -> str:
    rows_tex = []
    for row in toc_rows:
        rows_tex.append(
            f"W{row['week']:02d} & {tex_escape_plain(row['date'])} & "
            f"{row['title_tex']} & {tex_escape_plain(row['sources_short'])} & "
            f"{row['start_p']}--{row['end_p']} \\\\"
        )
    toc_body = "\n".join(rows_tex)

    sources_items = []
    for key, meta in manifest["sources"].items():
        sources_items.append(
            f"\\item \\textbf{{{tex_escape_plain(meta['short'])}}} --- "
            f"\\emph{{{tex_escape_plain(meta['title'])}}}, "
            f"\\texttt{{arXiv:{tex_escape_plain(meta['arxiv'])}}}."
        )
    sources_list = "\n".join(sources_items)

    tpl = r"""\documentclass[10pt,letterpaper]{article}
\usepackage[margin=0.72in,top=0.68in,bottom=0.68in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb}
\usepackage{xcolor}
\usepackage{array,booktabs,tabularx,colortbl}
\usepackage{enumitem}
\usepackage{hyperref}

\definecolor{navy}{HTML}{1B365D}
\definecolor{slate}{HTML}{4A5568}
\definecolor{accent}{HTML}{2B6CB0}
\definecolor{tint}{HTML}{F0F4F8}
\definecolor{rulecol}{HTML}{CBD5E0}

\pagestyle{empty}
\setlength{\parindent}{0pt}

\begin{document}

% ==================== PAGE 1: COVER PAGE ====================
\vspace*{0.22in}
\noindent\colorbox{navy}{%
  \parbox{\dimexpr\textwidth-2\fboxsep\relax}{%
    \vspace{0.26in}
    \hspace{0.22in}\begin{minipage}{\dimexpr\textwidth-0.50in\relax}
      {\color{white!80!accent}\small\bfseries\textsc{Spring 2027 Graduate \& Research Seminar Reader}}\\[0.14in]
      {\color{white}\LARGE\bfseries Modern Group Theory in Physics}\\[0.08in]
      {\color{white!92!tint}\large Applications to Quantum Many-Body Physics \& Quantum Information}
    \end{minipage}
    \vspace{0.26in}
  }%
}

\vspace{0.22in}
\begin{tabularx}{\textwidth}{@{} l X @{}}
\toprule
\textbf{Schedule} & __SCHEDULE_SUMMARY__ (14 weekly sessions) \\
\textbf{Format} & Hybrid: Weeks 1--5 Foundational Lectures $\cdot$ Weeks 6--10 Core Applications $\cdot$ Weeks 11--14 Research Paper Talks \\
\textbf{Structure} & Curated page excerpts from 17 open-access arXiv tutorials \& reviews, preceded by unified notation \& weekly bridge notes \\
\bottomrule
\end{tabularx}

\vspace{0.18in}
{\color{navy}\large\bfseries How to Use This Unified Reading Packet}
\vspace{0.05in}

This packet collects the \textbf{exact corresponding sections} from 17 open-access arXiv tutorials and reviews so every seminar week sits in one continuous, consistent volume:
\begin{itemize}[leftmargin=1.4em,itemsep=2pt,topsep=3pt]
  \item \textbf{Unified Notation Dictionary (Page 2):} Reconciles differing mathematical conventions across condensed-matter and quantum-information papers before you dive in.
  \item \textbf{Weekly Bridge Pages:} Each week begins with a single-page seminar note connecting the topic to prior weeks, translating that week's paper notation into our shared notation, highlighting the exact theorems/equations to focus on, and listing discussion questions.
  \item \textbf{Consistent Page Format \& Attribution:} Original arXiv pages are normalized to US Letter with crisp vector rendering, continuous packet page numbers at the bottom, and exact source citations (\texttt{arXiv} ID + original page number) in the top-right header.
\end{itemize}

\vspace{0.14in}
{\color{navy}\large\bfseries Attribution \& Open-Access Notice}
\vspace{0.04in}

{\footnotesize\color{slate}
All excerpted research and tutorial pages remain the intellectual property of their respective authors and are compiled strictly for local academic seminar study from publicly posted arXiv manuscripts. Full source list:
\begin{itemize}[leftmargin=1.3em,itemsep=0.5pt,topsep=2pt]
__SOURCES_LIST__
\end{itemize}
}

\newpage

% ==================== PAGE 2: UNIFIED NOTATION DICTIONARY ====================
{\color{navy}\Large\bfseries Unified Notation \& Convention Dictionary}\par
\vspace{0.05in}
{\color{slate}\small Different communities (quantum information, condensed matter, and high-energy theory) use different symbols for identical algebraic objects. Use this table as a Rosetta Stone across Weeks 1--14.}\par
\vspace{0.12in}

\renewcommand{\arraystretch}{1.22}
\footnotesize
\begin{tabularx}{\textwidth}{@{} >{\bfseries}p{1.45in} >{\raggedright\arraybackslash}p{1.65in} X @{}}
\toprule
\rowcolor{tint} Concept & Seminar Standard & Source Paper Variants \& Meaning \\
\midrule
Group representation & $U(g)$ on $\mathcal{H}$ & Ragone: $R(g)$; Cirac: $u_g$; Zeng: $U(g)$ (physical) vs.\ $M(g)$ (virtual). \\
Projective 2-cocycle & $\omega(g,h) \in H^2(G,U(1))$ & $U(g)U(h) = \omega(g,h)U(gh)$; classifies central extensions \& 1D bosonic SPTs. \\
Isotypic decomposition & $\bigoplus_\lambda \mathcal{Q}_\lambda \otimes \mathcal{M}_\lambda$ & Irrep space $\mathcal{Q}_\lambda$ (dim $d_\lambda$) $\otimes$ multiplicity space $\mathcal{M}_\lambda$ (dim $m_\lambda$). \\
Commutant algebra & $\mathcal{C} = \mathrm{Comm}(\mathcal{A})$ & Operators commuting with all $A \in \mathcal{A}$; governs DFS (W3), Haar twirls (W7), and Hilbert space fragmentation (W13). \\
Schur--Weyl duality & $(\mathbb{C}^d)^{\otimes n} \cong \bigoplus_{\lambda\vdash n} \mathcal{Q}_\lambda \otimes \mathcal{P}_\lambda$ & $\mathcal{Q}_\lambda$: $U(d)$ Weyl module; $\mathcal{P}_\lambda$: $S_n$ Specht module; $\mathrm{Sym}^n(\mathbb{C}^d) = \vee^n \mathbb{C}^d$ (Harrow). \\
Pauli \& Clifford groups & $\mathcal{P}_n$, $\mathcal{C}_n$ & Gottesman: $\mathsf{P}_n$, stabilizer $S \subset \mathcal{P}_n$, normalizer $N(S)$, quotient $\mathcal{C}_n/\mathcal{P}_n \cong \mathrm{Sp}(2n,\mathbb{F}_2)$. \\
Space / little group & $\{R|\mathbf{t}\} \in G$, $G_{\mathbf{q}}$, $G_{\mathbf{k}}$ & Cano \& Bradlyn: Wyckoff site-symmetry $G_{\mathbf{q}}$, momentum little group $G_{\mathbf{k}}$, induced band rep $(\rho \uparrow G)$. \\
Haar $t$-fold twirl & $\Phi^{(t)}(O) = \int d\mu_H\, U^{\otimes t} O (U^\dagger)^{\otimes t}$ & Mele writes $\mathcal{M}^{(k)}_{\mu_H}(O)$ with $k=t$; expanded in $S_t$ permutations via Weingarten matrix $\mathrm{Wg}(\sigma\tau^{-1}, d)$. \\
Virtual MPS symmetry & $u_g A = e^{i\phi_g}(V_g \otimes V_g^\dagger)A$ & Cirac / Zeng: $V_g$ forms a projective rep on the virtual bond space; protects entanglement spectrum degeneracy. \\
Group twirling channel & $\mathcal{G}(\rho) = \int_G dg\, U(g)\rho U(g)^\dagger$ & Bartlett: superselection/reference-frame twirl; Ares: $\rho_{A,Q} = \sum_q \Pi_q \rho_A \Pi_q$ defines entanglement asymmetry $\Delta S_A$. \\
Quantum double & $D(G)$ & Kitaev: lattice gauge model for finite group $G$; anyons labeled by $(C,\pi)$ (conjugacy class + centralizer irrep). \\
Dynamical Lie algebra & $\mathfrak{g} = \langle iH_k \rangle_{\mathrm{Lie}} \subseteq \mathfrak{su}(2^n)$ & Ragone (2024): variance scales as $\mathcal{P}_{\mathfrak{g}}(\rho)\mathcal{P}_{\mathfrak{g}}(O)/\dim(\mathfrak{g})$. \\
Higher SPT cocycle & $\nu_{d+1} \in H^{d+1}(G, U(1))$ & Zeng / Senthil: classifies $d$-spatial-dimensional bosonic SPT phases and boundary 't Hooft anomalies. \\
Scar raising algebra & $[H, Q^\dagger]|\psi_n\rangle = \omega Q^\dagger |\psi_n\rangle$ & Moudgalya et al.: restricted spectrum-generating algebra (RSGA) embedding exact non-thermal towers. \\
Generalized symmetry & $U_g(M_{D-p-1})$, $\mathsf{D}$ & McGreevy: $p$-form symmetry on codim-$(p+1)$ manifold; Shao: non-invertible Kramers--Wannier $\mathsf{D}^2 = (1+\eta)T$. \\
\bottomrule
\end{tabularx}

\vspace{0.16in}
\noindent\colorbox{tint}{%
  \parbox{\dimexpr\textwidth-2\fboxsep\relax}{%
    \vspace{0.08in}
    \hspace{0.1in}\begin{minipage}{\dimexpr\textwidth-0.25in\relax}
      \small\textbf{\color{navy}Three Recurring Unifying Principles Across All 14 Weeks:}\\[3pt]
      \textbf{1.\ Double-Commutant / Block Decomposition:} Symmetry decomposes Hilbert space into $\bigoplus_\lambda \mathcal{Q}_\lambda \otimes \mathcal{M}_\lambda$, simultaneously giving DFS (W3), Schur--Weyl (W4), Haar Weingarten calculus (W7), and Hilbert space fragmentation (W13).\\
      \textbf{2.\ Projective Phases \& Cohomology:} Ray invariance in QM produces 2-cocycles (W1), which generate Pauli anticommutation (W5), 1D SPT edge modes (W8), and higher-dimensional boundary anomalies (W12).\\
      \textbf{3.\ Gauging \& Duality:} Gauging global symmetries maps product/SPT states into topological codes $D(G)$ (W10) and leads naturally to higher-form and non-invertible symmetries (W14).
    \end{minipage}
    \vspace{0.08in}
  }%
}

\newpage

% ==================== PAGE 3: MASTER CONTENTS ====================
{\color{navy}\Large\bfseries Master Table of Contents \& Excerpt Map}\par
\vspace{0.05in}
{\color{slate}\small Packet page numbers below refer to the continuous numbering stamped at the bottom of every page in this compiled reader.}\par
\vspace{0.12in}

\renewcommand{\arraystretch}{1.24}
\footnotesize
\begin{tabularx}{\textwidth}{@{} c l >{\raggedright\arraybackslash}X >{\raggedright\arraybackslash}p{1.55in} r @{}}
\toprule
\rowcolor{tint} \textbf{Wk} & \textbf{Date} & \textbf{Seminar Topic} & \textbf{Excerpted ArXiv Sources} & \textbf{Pages} \\
\midrule
__TOC_BODY__
\bottomrule
\end{tabularx}

\vspace{0.18in}
{\small\color{slate}\raggedright
\textbf{Reproducing or Updating This Packet:} Edit \texttt{reader/manifest.json} to adjust page ranges or bridge notes, then run \texttt{python3 scripts/build\_reader\_packet.py} from the repository root.\\[3pt]
Standalone weekly handouts are also generated at \texttt{reader/output/weekly/week-XX.pdf}.
}

\end{document}
"""
    return (
        tpl.replace("__SCHEDULE_SUMMARY__", tex_escape_plain(manifest["schedule_summary"]))
        .replace("__SOURCES_LIST__", sources_list)
        .replace("__TOC_BODY__", toc_body)
    )


def build_week_bridges_tex(manifest: dict, schedule_by_week: dict[int, dict]) -> str:
    pages_tex = []
    for w in manifest["weeks"]:
        wk = w["week"]
        sched = schedule_by_week.get(wk, {})
        questions = sched.get("guiding_questions", [])

        nb_items = "\n".join(f"  \\item {tex_escape_mixed(x)}" for x in w["notation_bridge"])
        rf_items = "\n".join(f"  \\item {tex_escape_mixed(x)}" for x in w["reading_focus"])
        q_items = "\n".join(f"  \\item {tex_escape_question(q)}" for q in questions)

        ex_rows = []
        total_ex_pages = 0
        for ex in w["excerpts"]:
            src = manifest["sources"][ex["source"]]
            cnt = ex["end_page"] - ex["start_page"] + 1
            total_ex_pages += cnt
            ex_rows.append(
                f"{tex_escape_plain(src['short'])} (\\texttt{{arXiv:{tex_escape_plain(src['arxiv'])}}}) & "
                f"{tex_escape_question(ex['section_label'])} & pp.\\ {ex['start_page']}--{ex['end_page']} ({cnt}\\,pp.) \\\\"
            )
        ex_table = "\n".join(ex_rows)

        page_tpl = r"""
\noindent\colorbox{navy}{%
  \parbox{\dimexpr\textwidth-2\fboxsep\relax}{%
    \vspace{0.15in}
    \hspace{0.15in}\begin{minipage}{\dimexpr\textwidth-0.36in\relax}
      \raggedright
      {\color{white!82!accent}\footnotesize\bfseries\textsc{__PART__ \quad|\quad __TRACK__ \quad|\quad __DATE__}}\\[0.08in]
      {\color{white}\Large\bfseries Week __WK__: __TITLE_TEX__}
    \end{minipage}
    \vspace{0.15in}
  }%
}

\vspace{0.14in}
\noindent\colorbox{tint}{%
  \parbox{\dimexpr\textwidth-2\fboxsep\relax}{%
    \vspace{0.08in}
    \hspace{0.1in}\begin{minipage}{\dimexpr\textwidth-0.25in\relax}
      \textbf{\color{navy}How This Connects to the Seminar Arc:}\\[2pt]
      {\small __CONNECTION__}
    \end{minipage}
    \vspace{0.08in}
  }%
}

\vspace{0.14in}
{\color{navy}\normalsize\bfseries 1. Notation Bridge (Paper Conventions $\leftrightarrow$ Seminar Standard)}
\begin{itemize}[leftmargin=1.4em,itemsep=2pt,topsep=3pt]
__NB_ITEMS__
\end{itemize}

\vspace{0.09in}
{\color{navy}\normalsize\bfseries 2. Guided Reading Focus}
\begin{itemize}[leftmargin=1.4em,itemsep=2pt,topsep=3pt]
__RF_ITEMS__
\end{itemize}

\vspace{0.09in}
{\color{navy}\normalsize\bfseries 3. Excerpted Pages Included Immediately Following (__TOTAL_EX_PAGES__ Pages)}
\vspace{0.04in}

\renewcommand{\arraystretch}{1.20}
\footnotesize
\begin{tabularx}{\textwidth}{@{} >{\raggedright\arraybackslash}p{2.35in} >{\raggedright\arraybackslash}X r @{}}
\toprule
\rowcolor{tint} \textbf{Source} & \textbf{Included Section} & \textbf{Orig.\ Pages} \\
\midrule
__EX_TABLE__
\bottomrule
\end{tabularx}

\vspace{0.12in}
\normalsize
{\color{navy}\normalsize\bfseries 4. Discussion Questions for Friday's Session}
\begin{enumerate}[leftmargin=1.5em,itemsep=2pt,topsep=3pt]
__Q_ITEMS__
\end{enumerate}

\vfill
{\footnotesize\color{slate}\hrule\vspace{4pt}
Modern Group Theory in Physics Seminar (Spring 2027) \hfill Week __WK__ Bridge Note \hfill Turn page for original arXiv excerpts $\rightarrow$}
"""
        page_block = (
            page_tpl.replace("__PART__", tex_escape_plain(w["part"]))
            .replace("__TRACK__", tex_escape_plain(w["track"]))
            .replace("__DATE__", tex_escape_plain(w["date"]))
            .replace("__WK__", f"{wk:02d}")
            .replace("__TITLE_TEX__", w["title_tex"])
            .replace("__CONNECTION__", tex_escape_mixed(w["connection"]))
            .replace("__NB_ITEMS__", nb_items)
            .replace("__RF_ITEMS__", rf_items)
            .replace("__TOTAL_EX_PAGES__", str(total_ex_pages))
            .replace("__EX_TABLE__", ex_table)
            .replace("__Q_ITEMS__", q_items)
        )
        pages_tex.append(page_block)

    body = "\n\\newpage\n".join(pages_tex)
    doc_tpl = r"""\documentclass[10pt,letterpaper]{article}
\usepackage[margin=0.72in,top=0.60in,bottom=0.58in]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb}
\usepackage{xcolor}
\usepackage{array,booktabs,tabularx,colortbl}
\usepackage{enumitem}

\definecolor{navy}{HTML}{1B365D}
\definecolor{slate}{HTML}{4A5568}
\definecolor{accent}{HTML}{2B6CB0}
\definecolor{tint}{HTML}{F0F4F8}

\pagestyle{empty}
\setlength{\parindent}{0pt}

\begin{document}
__BODY__
\end{document}
"""
    return doc_tpl.replace("__BODY__", body)


def compile_latex(pdflatex: str, tex_path: Path) -> Path:
    cmd = [
        pdflatex,
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-output-directory={tex_path.parent}",
        str(tex_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stdout[-2500:], file=sys.stderr)
        print(res.stderr[-1000:], file=sys.stderr)
        raise RuntimeError(f"pdflatex failed on {tex_path.name}")
    return tex_path.with_suffix(".pdf")


def stamp_excerpt_page(
    target_doc: fitz.Document,
    src_doc: fitz.Document,
    orig_page_1based: int,
    week: int,
    src_short: str,
    arxiv_id: str,
    packet_page_num: int,
    is_weekly: bool = False,
) -> None:
    page = target_doc.new_page(width=LETTER_W, height=LETTER_H)
    page.show_pdf_page(
        CONTENT_RECT,
        src_doc,
        orig_page_1based - 1,
        keep_proportion=True,
    )

    # Top running header
    left_hdr = f"Modern Group Theory in Physics Seminar (Spring 2027)  |  Week {week:02d}"
    right_hdr = f"{src_short} (arXiv:{arxiv_id})  |  orig. p. {orig_page_1based}"
    page.insert_text(
        fitz.Point(24.0, 20.5),
        left_hdr,
        fontsize=7.8,
        fontname="helv",
        color=HEADER_COLOR,
    )
    right_w = fitz.get_text_length(right_hdr, fontname="helv", fontsize=7.8)
    page.insert_text(
        fitz.Point(LETTER_W - 24.0 - right_w, 20.5),
        right_hdr,
        fontsize=7.8,
        fontname="helv",
        color=HEADER_COLOR,
    )
    page.draw_line(
        fitz.Point(24.0, 25.5),
        fitz.Point(LETTER_W - 24.0, 25.5),
        color=RULE_COLOR,
        width=0.5,
    )

    # Bottom footer with continuous page number
    page.draw_line(
        fitz.Point(24.0, LETTER_H - 23.0),
        fitz.Point(LETTER_W - 24.0, LETTER_H - 23.0),
        color=RULE_COLOR,
        width=0.5,
    )
    lbl = f"Week {week:02d}  |  Page {packet_page_num}" if is_weekly else f"Page {packet_page_num}"
    lbl_w = fitz.get_text_length(lbl, fontname="helv", fontsize=8.2)
    page.insert_text(
        fitz.Point((LETTER_W - lbl_w) / 2.0, LETTER_H - 11.5),
        lbl,
        fontsize=8.2,
        fontname="helv",
        color=HEADER_COLOR,
    )


def stamp_bridge_page_num(page: fitz.Page, packet_page_num: int) -> None:
    lbl = f"Page {packet_page_num}"
    lbl_w = fitz.get_text_length(lbl, fontname="helv", fontsize=8.2)
    page.insert_text(
        fitz.Point((LETTER_W - lbl_w) / 2.0, LETTER_H - 12.0),
        lbl,
        fontsize=8.2,
        fontname="helv",
        color=HEADER_COLOR,
    )


def write_reader_guide_md(manifest: dict, toc_rows: list[dict], total_pages: int) -> None:
    lines = [
        "# Unified Seminar Reading Packet Guide (Spring 2027)",
        "",
        "<!-- Auto-generated from reader/manifest.json by scripts/build_reader_packet.py -->",
        "",
        "This directory defines a reproducible **unified seminar reading packet** that slices the exact relevant sections from 17 open-access arXiv tutorials/reviews and stitches them together with:",
        "",
        "- A **Cover Page & Attribution Sheet**",
        "- A **Unified Notation & Convention Dictionary** reconciling quantum-information and quantum-many-body symbols",
        "- **14 Per-Week Bridge Notes** (connecting each week to the seminar arc, translating notation, highlighting target theorems/equations, and listing discussion questions)",
        "- **Normalized US Letter pages** with running source attribution headers, continuous packet page numbers, and clickable PDF bookmarks",
        "- **Standalone weekly handout PDFs** (`reader/output/weekly/week-01.pdf` .. `week-14.pdf`)",
        "",
        "> **Why PDFs aren't committed to Git:** Source arXiv PDFs (`reader/source_pdfs/`) and assembled outputs (`reader/output/`) are gitignored to avoid binary bloat and respect arXiv licenses. Anyone can regenerate the exact same packet locally in two commands.",
        "",
        "---",
        "",
        "## Build Locally",
        "",
        "Requirements: Python 3 with PyMuPDF (`pip install pymupdf`) and `pdflatex`.",
        "",
        "```bash",
        "python3 scripts/download_sources.py",
        "python3 scripts/build_reader_packet.py",
        "```",
        "",
        f"Outputs (`{total_pages}` pages total in the combined reader):",
        "- `reader/output/Modern_Group_Theory_Seminar_Reader_Spring_2027.pdf`",
        "- `reader/output/weekly/week-01.pdf` through `week-14.pdf`",
        "",
        "---",
        "",
        "## Exact Section & Page Cuts (Weeks 1–14)",
        "",
        "| Wk | Date | Topic | Excerpted ArXiv Sections (Original PDF Pages) | Packet Pages |",
        "| :-: | :--- | :--- | :--- | :---: |",
    ]

    for w, row in zip(manifest["weeks"], toc_rows):
        ex_parts = []
        for ex in w["excerpts"]:
            src = manifest["sources"][ex["source"]]
            ex_parts.append(
                f"{src['short']} ([arXiv:{src['arxiv']}](https://arxiv.org/abs/{src['arxiv']})) "
                f"pp. {ex['start_page']}–{ex['end_page']} (*{ex['section_label']}*)"
            )
        lines.append(
            f"| {w['week']:02d} | {w['date']} | {w['title']} | "
            f"{'<br>'.join(ex_parts)} | {row['start_p']}–{row['end_p']} |"
        )

    lines.append("")
    GUIDE_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {GUIDE_MD.relative_to(REPO_ROOT)}")


def main() -> int:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    schedule = json.loads(SCHEDULE_PATH.read_text(encoding="utf-8"))
    schedule_by_week = {s["week"]: s for s in schedule["sessions"]}

    # Verify all required source PDFs exist & page ranges are in bounds
    opened_sources: dict[str, fitz.Document] = {}
    for w in manifest["weeks"]:
        for ex in w["excerpts"]:
            key = ex["source"]
            if key not in opened_sources:
                p = SOURCE_DIR / f"{key}.pdf"
                if not p.exists():
                    print(
                        f"Missing {p}. Run `python3 scripts/download_sources.py` first.",
                        file=sys.stderr,
                    )
                    return 1
                opened_sources[key] = fitz.open(p)
            doc = opened_sources[key]
            if not (1 <= ex["start_page"] <= ex["end_page"] <= len(doc)):
                raise ValueError(
                    f"Invalid page range {ex['start_page']}-{ex['end_page']} for {key} ({len(doc)} pages)"
                )

    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    WEEKLY_DIR.mkdir(parents=True, exist_ok=True)

    pdflatex = find_pdflatex()

    # Step 1: Compile per-week bridge pages
    bridges_tex = BUILD_DIR / "week_bridges.tex"
    bridges_tex.write_text(
        build_week_bridges_tex(manifest, schedule_by_week), encoding="utf-8"
    )
    bridges_pdf = compile_latex(pdflatex, bridges_tex)
    bridges_doc = fitz.open(bridges_pdf)
    if len(bridges_doc) != len(manifest["weeks"]):
        raise RuntimeError(
            f"Expected {len(manifest['weeks'])} single-page week bridges, got {len(bridges_doc)} pages! "
            "Check week_bridges.tex for overflow."
        )

    # Step 2: Two-pass frontmatter compile so TOC page numbers are 100% exact
    front_pages_guess = 3
    for _pass in range(2):
        cur_p = front_pages_guess + 1
        toc_rows = []
        for w in manifest["weeks"]:
            start_p = cur_p
            cur_p += 1  # week bridge page
            uniq_sources = []
            for ex in w["excerpts"]:
                cur_p += ex["end_page"] - ex["start_page"] + 1
                short = manifest["sources"][ex["source"]]["short"].split("(")[0].strip()
                if short not in uniq_sources:
                    uniq_sources.append(short)
            end_p = cur_p - 1
            toc_rows.append(
                {
                    "week": w["week"],
                    "date": w["date"],
                    "title_tex": w["title_tex"],
                    "sources_short": ", ".join(uniq_sources),
                    "start_p": start_p,
                    "end_p": end_p,
                }
            )
        front_tex = BUILD_DIR / "frontmatter.tex"
        front_tex.write_text(build_frontmatter_tex(manifest, toc_rows), encoding="utf-8")
        front_pdf = compile_latex(pdflatex, front_tex)
        front_doc = fitz.open(front_pdf)
        if len(front_doc) == front_pages_guess:
            break
        front_pages_guess = len(front_doc)

    # Step 3: Assemble combined PDF and standalone weekly PDFs
    combined = fitz.open()
    combined.insert_pdf(front_doc)

    toc_bookmarks: list[list] = [
        [1, "Title Page & Overview", 1],
        [1, "Unified Notation & Convention Dictionary", 2],
        [1, "Master Table of Contents", 3],
    ]

    current_part = None
    for idx, w in enumerate(manifest["weeks"]):
        wk = w["week"]
        if w["part"] != current_part:
            current_part = w["part"]
            toc_bookmarks.append([1, current_part, len(combined) + 1])

        week_start_page = len(combined) + 1
        toc_bookmarks.append([2, f"Week {wk:02d}: {w['title']}", week_start_page])

        # Add bridge page to combined
        combined.insert_pdf(bridges_doc, from_page=idx, to_page=idx)
        stamp_bridge_page_num(combined[-1], len(combined))

        # Standalone weekly PDF
        weekly_doc = fitz.open()
        weekly_doc.insert_pdf(bridges_doc, from_page=idx, to_page=idx)
        weekly_toc = [[1, f"Week {wk:02d} Bridge Note: {w['title']}", 1]]

        for ex in w["excerpts"]:
            src_key = ex["source"]
            src_meta = manifest["sources"][src_key]
            src_doc = opened_sources[src_key]
            ex_label = (
                f"{src_meta['short']} — {ex['section_label']} "
                f"(pp. {ex['start_page']}–{ex['end_page']})"
            )
            toc_bookmarks.append([3, ex_label, len(combined) + 1])
            weekly_toc.append([2, ex_label, len(weekly_doc) + 1])

            for orig_p in range(ex["start_page"], ex["end_page"] + 1):
                stamp_excerpt_page(
                    combined,
                    src_doc,
                    orig_p,
                    wk,
                    src_meta["short"],
                    src_meta["arxiv"],
                    len(combined) + 1,
                    is_weekly=False,
                )
                stamp_excerpt_page(
                    weekly_doc,
                    src_doc,
                    orig_p,
                    wk,
                    src_meta["short"],
                    src_meta["arxiv"],
                    len(weekly_doc) + 1,
                    is_weekly=True,
                )

        weekly_doc.set_toc(weekly_toc)
        weekly_doc.set_metadata(
            {
                "title": f"Modern Group Theory Seminar — Week {wk:02d}: {w['title']}",
                "author": "Modern Group Theory in Physics Seminar (Spring 2027)",
                "subject": w["part"],
            }
        )
        weekly_path = WEEKLY_DIR / f"week-{wk:02d}.pdf"
        weekly_doc.save(weekly_path, garbage=3, deflate=True)
        weekly_doc.close()

    combined.set_toc(toc_bookmarks)
    combined.set_metadata(
        {
            "title": manifest["title"],
            "author": "Modern Group Theory in Physics Seminar (Spring 2027)",
            "subject": manifest["subtitle"],
        }
    )
    combined.save(COMBINED_PDF, garbage=4, deflate=True)
    total_pages = len(combined)
    combined.close()

    print(f"Built {COMBINED_PDF.relative_to(REPO_ROOT)} ({total_pages} pages, {COMBINED_PDF.stat().st_size // 1024} KB)")
    print(f"Built 14 weekly handouts in {WEEKLY_DIR.relative_to(REPO_ROOT)}/")

    write_reader_guide_md(manifest, toc_rows, total_pages)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
