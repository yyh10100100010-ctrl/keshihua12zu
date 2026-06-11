# Q3-b: Future Oceanus Folk Star Prediction

Question: Based on the extracted features, predict the three Oceanus Folk new stars most likely to rise in the next five years.

Code:

- `group_links_by_source.py`: counts person-level graph connectivity.
- `extract_top3_person_data.py`: extracts candidate artist feature data after excluding the current top three.

Inputs:

- `MC1_graph.json`
- `source_person_counts.csv`

Output:

- `output/exclude_top3_remain97_person_data.json`

## Prediction Features

Future-star candidates are selected from high-connectivity people in the graph after excluding the already dominant top-three artists. The candidate data file records each person's works, roles, genres, notable works, upstream counts, and downstream counts.

Recommended scoring formula:

| Feature | Weight |
|---|---:|
| Downstream influence count | 30% |
| Notable work count | 22% |
| Post-2025 work count | 18% |
| Genre diversity | 12% |
| Role diversity | 10% |
| Latest work year | 5% |
| Oceanus Folk affinity | 3% |

This keeps the final model as a seven-feature, 100-point weighting scheme. It is explainable and aligned with the evidence used in Q1 and Q2.

Run:

```bash
python group_links_by_source.py
python extract_top3_person_data.py
```
