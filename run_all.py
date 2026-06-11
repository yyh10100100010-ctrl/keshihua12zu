"""Run the main VAST 2025 MC1 analysis and visualization scripts.

Usage:
    python run_all.py
    python run_all.py --continue-on-error
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent

TASKS = [
    ("Q1 data extraction and static figures", "questions/q1/analysis/q1_sailor_shift.py"),
    ("Q1 paper-style figures", "questions/q1/analysis/q1_advanced_static_figures.py"),
    ("Q1 interactive dashboard", "questions/q1/analysis/build_q1_interactive_pro.py"),
    ("Q1 3D command center", "questions/q1/analysis/build_q1_3d_dashboard.py"),
    ("Q2-a temporal diffusion", "questions/q2/q2_a_temporal_diffusion/task2-1.py"),
    ("Q2-b genres and artists", "questions/q2/q2_b_genres_and_artists/task2-2.py"),
    ("Q2-c Oceanus Folk evolution", "questions/q2/q2_c_oceanus_evolution/task2-3.py"),
    ("Q3-a artist career dashboard", "questions/q3/q3_a_artist_career_patterns/top3_person_dashboard.py"),
    ("Q3-b person connectivity counts", "questions/q3/q3_b_future_star_prediction/group_links_by_source.py"),
    ("Q3-b future-star candidate extraction", "questions/q3/q3_b_future_star_prediction/extract_top3_person_data.py"),
]


def run_task(label: str, script_rel: str) -> int:
    script = ROOT / script_rel
    print(f"\n=== {label} ===")
    print(f"Running: {script_rel}")
    result = subprocess.run([sys.executable, script.name], cwd=script.parent)
    if result.returncode == 0:
        print(f"OK: {label}")
    else:
        print(f"FAILED: {label} exited with {result.returncode}")
    return result.returncode


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--continue-on-error",
        action="store_true",
        help="Run remaining tasks even if one task fails.",
    )
    args = parser.parse_args()

    failures: list[tuple[str, int]] = []
    for label, script_rel in TASKS:
        code = run_task(label, script_rel)
        if code:
            failures.append((label, code))
            if not args.continue_on_error:
                break

    if failures:
        print("\nSome tasks failed:")
        for label, code in failures:
            print(f"- {label}: {code}")
        print("\nInstall dependencies first with: pip install -r requirements.txt")
        return 1

    print("\nAll tasks completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
