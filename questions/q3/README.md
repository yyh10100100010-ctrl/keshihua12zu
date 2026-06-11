# Q3: Artist Patterns And Future Star Prediction

Q3 has two parts:

- Q3-a: compare representative artist career trajectories, popularity growth, and influence patterns.
- Q3-b: predict the three Oceanus Folk artists most likely to rise in the next five years.

## Folders

- `q3_a_artist_career_patterns/`: top-three dashboard for representative artists.
- `q3_b_future_star_prediction/`: pipeline for candidate ranking and future-star prediction data.
- `prototypes/`: exploratory HTML prototypes.

## Run

```bash
cd questions/q3/q3_a_artist_career_patterns
python top3_person_dashboard.py

cd ../q3_b_future_star_prediction
python group_links_by_source.py
python extract_top3_person_data.py
```

## Modeling Logic

The Q3 pipeline separates two tasks:

- Q3-a compares three representative artists using career works, year-by-year output, role coverage, genre coverage, and influence counts.
- Q3-b ranks future-star candidates after excluding the current top-three artists from the candidate pool.

The prediction score is designed as a transparent heuristic rather than a black-box machine-learning model. It combines seven interpretable features:

| Feature | Weight | Meaning |
|---|---:|---|
| Downstream influence count | 30% | Total times the artist's works are cited or reached by influence relations such as `InStyleOf`, `CoverOf`, and `DirectlySamples`. |
| Notable work count | 22% | Number of works marked as notable in the graph. |
| Post-2025 activity | 18% | Count of works released in or after 2025, used as a momentum signal. |
| Genre diversity | 12% | Number of distinct genres covered by the artist's works. |
| Role diversity | 10% | Breadth of music-industry roles, including performer, composer, lyricist, and producer. |
| Latest work year | 5% | Recency adjustment based on the artist's most recent work. |
| Oceanus Folk affinity | 3% | Bonus for candidates with existing Oceanus Folk work evidence. |

The weights sum to 100%. They are intentionally simple so the ranking can be audited and explained in the final presentation.
