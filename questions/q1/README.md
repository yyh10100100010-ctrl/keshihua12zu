# Q1: Sailor Shift Personal Career Portrait

Q1 answers three sub-questions:

- Q1-a: Which musicians, works, and genres influenced Sailor Shift across her career?
- Q1-b: Who did Sailor Shift collaborate with?
- Q1-c: Who did Sailor Shift influence directly or indirectly, and how did that affect the Oceanus Folk community?

## Main Code

- `analysis/q1_sailor_shift.py`: extracts Sailor-centered upstream influence, collaboration, and downstream influence data from `MC1_graph.json`.
- `analysis/build_q1_interactive_pro.py`: builds the polished interactive Q1 HTML.
- `analysis/build_q1_3d_dashboard.py`: builds the 3D command-center style Q1 dashboard.
- `analysis/q1_advanced_static_figures.py`: generates paper-style static figures.

## Sub-question Folders

- `q1_a_influence_sources/`: upstream influence table and explanation.
- `q1_b_collaboration_network/`: collaboration-network notes and generated figures.
- `q1_c_downstream_impact/`: downstream influence tables.

## Run

```bash
cd questions/q1
python analysis/q1_sailor_shift.py
python analysis/build_q1_interactive_pro.py
python analysis/build_q1_3d_dashboard.py
```

Generated files are written under `outputs/`.
