#!/usr/bin/env python3
"""Download open-access arXiv tutorial PDFs locally into reader/source_pdfs/
so that scripts/build_reader_packet.py can slice and assemble the seminar reader.

Downloaded PDFs are gitignored to avoid binary repo bloat and respect arXiv licenses.

Usage:
    python3 scripts/download_sources.py
"""

from __future__ import annotations

import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "reader" / "source_pdfs"

SOURCES: list[tuple[str, str, str]] = [
    ("ragone_2022_gqML", "2210.07980", "Ragone et al. — Representation Theory for Geometric QML"),
    ("zeng_2015_qimm", "1508.02595", "Zeng, Chen, Zhou & Wen — Quantum Information Meets Quantum Matter"),
    ("harrow_2013_sym", "1308.6595", "Harrow — The Church of the Symmetric Subspace"),
    ("mele_2024_haar", "2307.08956", "Mele — Introduction to Haar Measure Tools in Quantum Information"),
    ("gottesman_2009_qec", "0904.2557", "Gottesman — Introduction to QEC and Fault-Tolerant QC"),
    ("cano_2020_tqc", "2006.04890", "Cano & Bradlyn — Band Representations & Topological Quantum Chemistry"),
    ("fisher_2022_rqc", "2207.14280", "Fisher, Khemani, Nahum & Vijay — Random Quantum Circuits"),
    ("cirac_2021_tns", "2011.12127", "Cirac et al. — MPS and PEPS: Concepts, Symmetries, Theorems"),
    ("bartlett_2007_qrf", "quant-ph/0610030", "Bartlett, Rudolph & Spekkens — Quantum Reference Frames & SSR"),
    ("faist_2020_covqec", "1902.07714", "Faist et al. — Continuous Symmetries & Approximate QEC"),
    ("kitaev_2003_anyons", "quant-ph/9707021", "Kitaev — Fault-Tolerant Quantum Computation by Anyons (D(G))"),
    ("ragone_2024_bp", "2309.09342", "Ragone et al. — Lie Algebraic Theory of Barren Plateaus"),
    ("senthil_2015_spt", "1405.4015", "Senthil — Symmetry-Protected Topological Phases of Quantum Matter"),
    ("moudgalya_2022_scars", "2109.00548", "Moudgalya, Regnault & Bernevig — Scars & Hilbert Space Fragmentation"),
    ("ares_2023_asym", "2207.14693", "Ares, Murciano & Calabrese — Entanglement Asymmetry"),
    ("mcgreevy_2023_gensym", "2204.03045", "McGreevy — Generalized Symmetries in Condensed Matter"),
    ("shao_2023_noninv", "2308.00747", "Shao — TASI Lectures on Non-Invertible Symmetries"),
]


def download_one(key: str, arxiv_id: str, title: str) -> bool:
    dest = OUT_DIR / f"{key}.pdf"
    if dest.exists() and dest.stat().st_size > 10_000:
        with dest.open("rb") as f:
            if f.read(5) == b"%PDF-":
                print(f"[skip] {key}.pdf already exists ({dest.stat().st_size // 1024} KB)")
                return True

    url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "ModernGroupTheorySeminarReader/1.0 (academic reading packet builder)"
        },
    )
    print(f"[get ] {arxiv_id:<17} -> {dest.name} ({title})")
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = resp.read()
    except (urllib.error.URLError, TimeoutError) as exc:
        print(f"[FAIL] {arxiv_id}: {exc}", file=sys.stderr)
        return False

    if not data.startswith(b"%PDF-"):
        print(f"[FAIL] {arxiv_id}: response is not a PDF (starts with {data[:20]!r})", file=sys.stderr)
        return False

    dest.write_bytes(data)
    print(f"[ ok ] saved {dest.name} ({len(data) // 1024} KB)")
    return True


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ok_all = True
    for i, (key, arxiv_id, title) in enumerate(SOURCES):
        ok = download_one(key, arxiv_id, title)
        ok_all = ok_all and ok
        if i < len(SOURCES) - 1:
            time.sleep(0.8)
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
