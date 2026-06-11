# Project Summary

## Background

This project answers VAST Challenge 2025 Mini-Challenge 1 by analyzing the music knowledge graph around Sailor Shift and Oceanus Folk. The work is organized around the three official questions: Sailor Shift's career portrait, Oceanus Folk's diffusion through the music world, and future Oceanus Folk star prediction.

## Q1: Sailor Shift Career Portrait

**Question focus:** Who influenced Sailor Shift, who collaborated with her, and who did she influence?

**Main finding:** Sailor Shift is not explained by a single upstream mentor. Her work draws from a broad cross-genre upstream pool, while her collaboration core centers on Ivy Echos and recurring creative partners. Her downstream impact travels from direct influence relationships into adjacent genres and later back into the broader Oceanus Folk community.

**Key outputs:**

- `questions/q1/outputs/html/Sailor Shift Q1 Interactive.html`
- `questions/q1/outputs/html/Sailor Shift Q1 3D Command Center.html`
- `questions/q1/q1_a_influence_sources/q1_upstream.csv`
- `questions/q1/q1_c_downstream_impact/q1_downstream.csv`

![Q1 ego network](../questions/q1/outputs/figures/q1_fig5_ego_network.png)

## Q2: Oceanus Folk Influence Diffusion

**Question focus:** Did Oceanus Folk spread gradually or in bursts, which genres/artists were most influenced, and how did Oceanus Folk itself evolve?

**Main finding:** Oceanus Folk influence is intermittent rather than gradually linear. The largest bursts occur around Sailor Shift's rise and peak creative period. Its strongest outward influence reaches Desert Rock, Dream Pop, Indie Folk, and Space Rock, while its contemporary inward inspiration is dominated by Indie Folk with additional electronic and atmospheric crossovers.

**Key outputs:**

- `questions/q2/q2_a_temporal_diffusion/output/task2-1_influence_timeline.html`
- `questions/q2/q2_b_genres_and_artists/output/task2-2_oceanus_influence.html`
- `questions/q2/q2_c_oceanus_evolution/output/task2-3_sunburst.html`

![Q2 influence timeline](../questions/q2/q2_a_temporal_diffusion/output/task2-1_influence_timeline.png)

## Q3: Artist Patterns And Future-Star Prediction

**Question focus:** What are the typical growth patterns of representative artists, and who are the three most likely future Oceanus Folk stars?

**Main finding:** The project models future-star potential using seven explainable indicators: downstream influence, notable works, post-2025 activity, genre diversity, role diversity, latest work year, and Oceanus Folk affinity. The dashboard compares representative career trajectories and highlights future candidates by score and feature profile.

**Prediction formula:** downstream influence 30%, notable works 22%, post-2025 activity 18%, genre diversity 12%, role diversity 10%, latest work year 5%, and Oceanus Folk affinity 3%.

**Top predicted candidates:** Angelika Osojca (0.767), Joshua Herring (0.695), and Andrew Williams (0.690).

**Key outputs:**

- `questions/q3/q3_a_artist_career_patterns/output/top3_person_dashboard.html`
- `questions/q3/q3_b_future_star_prediction/output/exclude_top3_remain97_person_data.json`

## Reproducibility

Install dependencies and run:

```bash
python run_all.py
```

The canonical raw graph is stored at `data/raw/MC1_graph.json`. Some sub-question folders keep local copies of processed or raw data so each question can be reproduced independently.
