# VAST Challenge 2025 MC1

This repository organizes the code and visualization outputs for Mini-Challenge 1 around the three major questions:

- Q1: Sailor Shift personal career portrait
- Q2: Oceanus Folk influence diffusion
- Q3: representative artist trajectories and future star prediction

The folder layout is designed for GitHub submission: each major question has its own README, and each sub-question has a direct code folder.

## Repository Structure

```text
data/raw/
  MC1_graph.json
docs/
  VAST 2025 MC1 Data Description.docx
questions/
  q1/
    q1_a_influence_sources/
    q1_b_collaboration_network/
    q1_c_downstream_impact/
  q2/
    q2_a_temporal_diffusion/
    q2_b_genres_and_artists/
    q2_c_oceanus_evolution/
  q3/
    q3_a_artist_career_patterns/
    q3_b_future_star_prediction/
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate`.

## GitHub Pages Entry

Open `index.html` after enabling GitHub Pages, or open it locally in a browser. It links to the final interactive Q1/Q2/Q3 HTML dashboards and key generated figures.

## Quick Run

Run everything:

```bash
python run_all.py
```

Run one question at a time by following the README inside `questions/q1`, `questions/q2`, or `questions/q3`.

Most visualization scripts write HTML files into an `output/` or `outputs/` folder. Open the generated HTML in a browser to inspect the interactive charts.

## Notes

- Large generated screenshots, logs, and temporary LaTeX build files were intentionally excluded.
- Q1 also includes final interactive HTML dashboards under `questions/q1/outputs/html/`.
- Q2 includes both Python analysis scripts and polished web assets used in the final presentation.
- Q3 includes both the top-three representative artist dashboard and the future-star prediction pipeline.
- `data/raw/MC1_graph.json` is the canonical raw graph. Some sub-question folders keep local data copies so scripts can be run directly from those folders.

## Submission Helper

The `submission/` folder contains a checklist and placeholders for official VAST-style submission materials such as the answer page, summary form, and video link.
