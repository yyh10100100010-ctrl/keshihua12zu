import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "MC1_graph.json"
OUT = ROOT / "outputs" / "figures"
REPORTS = ROOT / "outputs" / "reports"
REPORTS.mkdir(parents=True, exist_ok=True)
OUT.mkdir(exist_ok=True)

INFLUENCE_EDGES = {
    "InStyleOf",
    "InterpolatesFrom",
    "CoverOf",
    "LyricalReferenceTo",
    "DirectlySamples",
}
CREATOR_EDGES = {"PerformerOf", "ComposerOf", "LyricistOf", "ProducerOf"}


def year(node):
    for key in ("notoriety_date", "release_date", "written_date"):
        val = node.get(key)
        if val and str(val).isdigit():
            return int(val)
    return None


def display(node):
    stage = node.get("stage_name")
    if stage:
        return stage.strip()
    return node.get("name", f"id:{node['id']}")


def short(text, limit=26):
    text = str(text)
    return text if len(text) <= limit else text[: limit - 1] + "…"


with DATA.open(encoding="utf-8") as f:
    graph = json.load(f)

nodes = {n["id"]: n for n in graph["nodes"]}
edges = graph["links"]
out_edges = defaultdict(list)
in_edges = defaultdict(list)
for e in edges:
    out_edges[e["source"]].append(e)
    in_edges[e["target"]].append(e)

sailor = next(n for n in graph["nodes"] if n.get("name") == "Sailor Shift")
sailor_id = sailor["id"]

# Sailor's own credited works.
sailor_work_roles = defaultdict(set)
for e in out_edges[sailor_id]:
    if e["Edge Type"] in CREATOR_EDGES:
        sailor_work_roles[e["target"]].add(e["Edge Type"])

sailor_works = sorted(sailor_work_roles, key=lambda i: (year(nodes[i]) or 9999, display(nodes[i])))

# Musical groups that include Sailor, and their works.
sailor_groups = [e["target"] for e in out_edges[sailor_id] if e["Edge Type"] == "MemberOf"]
group_work_roles = defaultdict(set)
for gid in sailor_groups:
    for e in out_edges[gid]:
        if e["Edge Type"] in CREATOR_EDGES:
            group_work_roles[e["target"]].add(e["Edge Type"])

career_work_ids = set(sailor_works) | set(group_work_roles)

# Upstream influences on Sailor's works.
upstream = []
direct_upstream_actors = []
for e in out_edges[sailor_id]:
    if e["Edge Type"] in INFLUENCE_EDGES:
        target = nodes[e["target"]]
        direct_upstream_actors.append(
            {
                "work": sailor_id,
                "work_name": "Sailor Shift",
                "work_year": None,
                "work_genre": None,
                "edge": e["Edge Type"],
                "target": e["target"],
                "target_name": display(target),
                "target_type": target.get("Node Type"),
                "target_year": year(target),
                "target_genre": target.get("genre"),
            }
        )

for wid in career_work_ids:
    w = nodes[wid]
    for e in out_edges[wid]:
        if e["Edge Type"] in INFLUENCE_EDGES:
            target = nodes[e["target"]]
            upstream.append(
                {
                    "work": wid,
                    "work_name": display(w),
                    "work_year": year(w),
                    "work_genre": w.get("genre"),
                    "edge": e["Edge Type"],
                    "target": e["target"],
                    "target_name": display(target),
                    "target_type": target.get("Node Type"),
                    "target_year": year(target),
                    "target_genre": target.get("genre"),
                }
            )
upstream.extend(direct_upstream_actors)

# Credit upstream influence to people/groups behind influenced works too.
influence_people = Counter()
influence_people_by_year = defaultdict(Counter)
influence_work_counter = Counter()
for item in upstream:
    target = nodes[item["target"]]
    wy = item["work_year"]
    if target.get("Node Type") in {"Person", "MusicalGroup"}:
        influence_people[item["target"]] += 1
        if wy:
            influence_people_by_year[wy][item["target"]] += 1
    elif target.get("Node Type") in {"Song", "Album"}:
        influence_work_counter[item["target"]] += 1
        creators = {
            e["source"]
            for e in in_edges[item["target"]]
            if e["Edge Type"] in CREATOR_EDGES and nodes[e["source"]].get("Node Type") in {"Person", "MusicalGroup"}
        }
        for cid in creators:
            influence_people[cid] += 1
            if wy:
                influence_people_by_year[wy][cid] += 1

# Collaborators: people/groups/labels sharing Sailor's works.
collab = Counter()
collab_roles = defaultdict(Counter)
for wid in career_work_ids:
    for e in in_edges[wid]:
        src = e["source"]
        if src == sailor_id:
            continue
        if e["Edge Type"] in CREATOR_EDGES:
            collab[src] += 1
            collab_roles[src][e["Edge Type"]] += 1
    for e in out_edges[wid]:
        if e["Edge Type"] in {"RecordedBy", "DistributedBy"}:
            collab[e["target"]] += 1
            collab_roles[e["target"]][e["Edge Type"]] += 1

# Downstream influence: later works that cite/style/sample/cover Sailor's works or Sailor directly.
downstream = []
direct_downstream_actors = []
for sid in set(career_work_ids) | {sailor_id}:
    for e in in_edges[sid]:
        if e["Edge Type"] in INFLUENCE_EDGES:
            src = nodes[e["source"]]
            if src.get("Node Type") in {"Song", "Album"}:
                downstream.append(
                    {
                        "source": e["source"],
                        "source_name": display(src),
                        "source_year": year(src),
                        "source_genre": src.get("genre"),
                        "edge": e["Edge Type"],
                        "target": sid,
                        "target_name": display(nodes[sid]),
                    }
                )
            elif sid == sailor_id and src.get("Node Type") in {"Person", "MusicalGroup"}:
                direct_downstream_actors.append(
                    {
                        "actor": e["source"],
                        "actor_name": display(src),
                        "actor_type": src.get("Node Type"),
                        "edge": e["Edge Type"],
                    }
                )

downstream_works = sorted({d["source"] for d in downstream}, key=lambda i: (year(nodes[i]) or 9999, display(nodes[i])))

indirect_downstream_work_ids = set(downstream_works)
for item in direct_downstream_actors:
    aid = item["actor"]
    for e in out_edges[aid]:
        if e["Edge Type"] in CREATOR_EDGES and nodes[e["target"]].get("Node Type") in {"Song", "Album"}:
            indirect_downstream_work_ids.add(e["target"])

downstream_people = Counter()
downstream_genres = Counter()
downstream_years = Counter()
oceanus_downstream = []
for wid in downstream_works:
    w = nodes[wid]
    if w.get("genre"):
        downstream_genres[w["genre"]] += 1
    wy = year(w)
    if wy:
        downstream_years[wy] += 1
    if w.get("genre") == "Oceanus Folk":
        oceanus_downstream.append(wid)
    for e in in_edges[wid]:
        if e["Edge Type"] in CREATOR_EDGES and nodes[e["source"]].get("Node Type") in {"Person", "MusicalGroup"}:
            downstream_people[e["source"]] += 1
for item in direct_downstream_actors:
    downstream_people[item["actor"]] += 1
for wid in indirect_downstream_work_ids - set(downstream_works):
    w = nodes[wid]
    if w.get("genre"):
        downstream_genres[w["genre"]] += 1
    wy = year(w)
    if wy:
        downstream_years[wy] += 1
    if w.get("genre") == "Oceanus Folk":
        oceanus_downstream.append(wid)

# Second-order broader Oceanus Folk effect: Oceanus Folk works reached from downstream works by another influence edge.
second_order_oceanus = set()
for wid in downstream_works:
    for e in in_edges[wid]:
        if e["Edge Type"] in INFLUENCE_EDGES:
            src = nodes[e["source"]]
            if src.get("Node Type") in {"Song", "Album"} and src.get("genre") == "Oceanus Folk":
                second_order_oceanus.add(e["source"])

def save_table(rows, cols, path):
    import csv

    targets = [ROOT / "analysis" / path]
    if path == "q1_upstream.csv":
        targets.append(ROOT / "q1_a_influence_sources" / path)
    elif path in {"q1_downstream.csv", "q1_directly_influenced_actors.csv"}:
        targets.append(ROOT / "q1_c_downstream_impact" / path)

    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(rows)


summary_lines = []
summary_lines.append(f"Sailor Shift id: {sailor_id}")
summary_lines.append(f"Credited Sailor works: {len(sailor_works)}")
for wid in sailor_works:
    n = nodes[wid]
    summary_lines.append(f"  {year(n)} | {display(n)} | {n.get('Node Type')} | {n.get('genre')} | {','.join(sorted(sailor_work_roles[wid]))}")
summary_lines.append(f"Groups: {', '.join(display(nodes[g]) for g in sailor_groups) or 'none'}")
summary_lines.append("")
summary_lines.append("Top upstream influence people/groups:")
for pid, c in influence_people.most_common(15):
    summary_lines.append(f"  {display(nodes[pid])}: {c} ({nodes[pid].get('Node Type')})")
summary_lines.append("")
summary_lines.append("Direct upstream influence works:")
for wid, c in influence_work_counter.most_common(15):
    n = nodes[wid]
    summary_lines.append(f"  {display(n)} ({year(n)}, {n.get('genre')}): {c}")
summary_lines.append("")
summary_lines.append("Top collaborators:")
for pid, c in collab.most_common(20):
    summary_lines.append(f"  {display(nodes[pid])}: {c} | {dict(collab_roles[pid])}")
summary_lines.append("")
summary_lines.append("Directly influenced people/groups:")
for item in direct_downstream_actors:
    summary_lines.append(f"  {item['actor_name']}: {item['edge']} ({item['actor_type']})")
summary_lines.append(f"Downstream influenced works directly citing Sailor works: {len(downstream_works)}")
summary_lines.append(f"Works by directly influenced actors: {len(indirect_downstream_work_ids - set(downstream_works))}")
summary_lines.append(f"Oceanus Folk downstream through direct/indirect paths: {len(set(oceanus_downstream))}; second order Oceanus Folk: {len(second_order_oceanus)}")
summary_lines.append("Top downstream people/groups:")
for pid, c in downstream_people.most_common(20):
    summary_lines.append(f"  {display(nodes[pid])}: {c} ({nodes[pid].get('Node Type')})")
summary_lines.append("Downstream genres:")
for genre, c in downstream_genres.most_common():
    summary_lines.append(f"  {genre}: {c}")

(REPORTS / "q1_summary.txt").write_text("\n".join(summary_lines), encoding="utf-8")

save_table(upstream, ["work_year", "work_name", "work_genre", "edge", "target_name", "target_type", "target_year", "target_genre"], "q1_upstream.csv")
save_table(downstream, ["source_year", "source_name", "source_genre", "edge", "target_name"], "q1_downstream.csv")
save_table(direct_downstream_actors, ["actor_name", "actor_type", "edge"], "q1_directly_influenced_actors.csv")

interactive_actor_work_map = {}
for item in direct_downstream_actors:
    aid = item["actor"]
    for e in out_edges[aid]:
        if e["Edge Type"] in CREATOR_EDGES and nodes[e["target"]].get("Node Type") in {"Song", "Album"}:
            w = nodes[e["target"]]
            key = (aid, e["target"])
            if key not in interactive_actor_work_map:
                interactive_actor_work_map[key] = {
                    "actor": display(nodes[aid]),
                    "actorId": aid,
                    "roles": [],
                    "work": display(w),
                    "workId": e["target"],
                    "year": year(w),
                    "genre": w.get("genre"),
                    "notable": bool(w.get("notable")),
                }
            interactive_actor_work_map[key]["roles"].append(e["Edge Type"])
interactive_actor_works = list(interactive_actor_work_map.values())

interactive = {
    "sailor": {"id": sailor_id, "name": "Sailor Shift", "group": [display(nodes[g]) for g in sailor_groups]},
    "careerWorks": [
        {
            "id": wid,
            "name": display(nodes[wid]),
            "type": nodes[wid].get("Node Type"),
            "year": year(nodes[wid]),
            "genre": nodes[wid].get("genre"),
            "notable": bool(nodes[wid].get("notable")),
            "roles": sorted(sailor_work_roles.get(wid, group_work_roles.get(wid, set()))),
            "upstreamCount": sum(1 for u in upstream if u["work"] == wid),
            "downstreamCount": sum(1 for d in downstream if d["target"] == wid),
        }
        for wid in sorted(career_work_ids, key=lambda i: (year(nodes[i]) or 9999, display(nodes[i])))
    ],
    "upstream": [
        {
            "sourceWork": u["work_name"],
            "sourceYear": u["work_year"],
            "sourceGenre": u["work_genre"],
            "edge": u["edge"],
            "target": u["target_name"],
            "targetType": u["target_type"],
            "targetYear": u["target_year"],
            "targetGenre": u["target_genre"],
        }
        for u in upstream
    ],
    "topInfluencers": [
        {"id": pid, "name": display(nodes[pid]), "type": nodes[pid].get("Node Type"), "count": c}
        for pid, c in influence_people.most_common(18)
    ],
    "collaborators": [
        {
            "id": pid,
            "name": display(nodes[pid]),
            "type": nodes[pid].get("Node Type"),
            "count": c,
            "roles": dict(collab_roles[pid]),
        }
        for pid, c in collab.most_common(24)
    ],
    "directlyInfluencedActors": [
        {"id": d["actor"], "name": d["actor_name"], "type": d["actor_type"], "edge": d["edge"]}
        for d in direct_downstream_actors
    ],
    "actorWorks": sorted(interactive_actor_works, key=lambda r: (r["year"] or 9999, r["actor"], r["work"])),
    "downstreamGenres": [{"genre": g, "count": c} for g, c in downstream_genres.most_common()],
    "downstreamYears": [{"year": y, "count": downstream_years[y]} for y in sorted(downstream_years)],
}
(ROOT / "analysis" / "q1_interactive_data.json").write_text(
    json.dumps(interactive, ensure_ascii=False, indent=2),
    encoding="utf-8",
)

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})

# Figure 1: career timeline with upstream/downstream counts.
years = sorted({year(nodes[w]) for w in career_work_ids if year(nodes[w])})
fig, ax = plt.subplots(figsize=(11, 4.8))
for wid in career_work_ids:
    n = nodes[wid]
    y = year(n)
    if not y:
        continue
    up = sum(1 for u in upstream if u["work"] == wid)
    down = sum(1 for d in downstream if d["target"] == wid)
    size = 160 + 90 * (up + down)
    ax.scatter(y, 1, s=size, color="#177e89", alpha=0.78, edgecolor="white", linewidth=1.2)
    ax.text(y, 1.08 + 0.08 * ((y + wid) % 3), short(display(n), 23), ha="center", va="bottom", fontsize=8)
    ax.text(y, 0.86, f"up {up} / down {down}", ha="center", va="top", fontsize=7, color="#555")
for d in downstream:
    if d["source_year"]:
        ax.scatter(d["source_year"], 0.45, s=45, color="#f2a541", alpha=0.5, edgecolor="none")
ax.set_ylim(0.15, 1.45)
ax.set_yticks([0.45, 1.0])
ax.set_yticklabels(["later works citing Sailor", "Sailor career works"])
ax.set_xlabel("year")
ax.set_title("Sailor Shift career works and influence activity")
ax.grid(axis="x", color="#ddd", linewidth=0.8)
fig.tight_layout()
fig.savefig(OUT / "q1_fig1_timeline.png", dpi=220)
plt.close(fig)

# Figure 2: top upstream people.
top_up = influence_people.most_common(10)
fig, ax = plt.subplots(figsize=(8, 5.2))
labels = [short(display(nodes[i]), 24) for i, _ in top_up][::-1]
vals = [c for _, c in top_up][::-1]
ax.barh(labels, vals, color="#2d6a4f")
ax.set_xlabel("influence links credited through Sailor works")
ax.set_title("People/groups most influencing Sailor Shift")
for i, v in enumerate(vals):
    ax.text(v + 0.05, i, str(v), va="center")
fig.tight_layout()
fig.savefig(OUT / "q1_fig2_upstream_influencers.png", dpi=220)
plt.close(fig)

# Figure 3: collaborators by role.
top_collab = collab.most_common(12)
roles = ["PerformerOf", "ComposerOf", "LyricistOf", "ProducerOf", "RecordedBy", "DistributedBy"]
colors = {
    "PerformerOf": "#1b9aaa",
    "ComposerOf": "#ef476f",
    "LyricistOf": "#ffd166",
    "ProducerOf": "#6a4c93",
    "RecordedBy": "#7f8c8d",
    "DistributedBy": "#2a9d8f",
}
fig, ax = plt.subplots(figsize=(9, 5.4))
left = [0] * len(top_collab)
labels = [short(display(nodes[i]), 26) for i, _ in top_collab]
for role in roles:
    vals = [collab_roles[i][role] for i, _ in top_collab]
    ax.barh(labels, vals, left=left, color=colors[role], label=role.replace("Of", ""), alpha=0.86)
    left = [a + b for a, b in zip(left, vals)]
ax.invert_yaxis()
ax.set_xlabel("shared credits with Sailor career works")
ax.set_title("Main collaborators and support organizations")
ax.legend(ncol=3, fontsize=7, frameon=False)
fig.tight_layout()
fig.savefig(OUT / "q1_fig3_collaborators.png", dpi=220)
plt.close(fig)

# Figure 4: downstream spread by year and genre.
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw={"width_ratios": [1.3, 1]})
ys = sorted(downstream_years)
ax1.plot(ys, [downstream_years[y] for y in ys], color="#d95d39", marker="o", linewidth=2)
ax1.set_title("Works influenced by Sailor over time")
ax1.set_xlabel("year")
ax1.set_ylabel("count")
ax1.grid(color="#ddd", linewidth=0.8)
top_genres = downstream_genres.most_common(10)
ax2.barh([g for g, _ in top_genres][::-1], [c for _, c in top_genres][::-1], color="#415a77")
ax2.set_title("Genres reached")
ax2.set_xlabel("influenced works")
fig.tight_layout()
fig.savefig(OUT / "q1_fig4_downstream_spread.png", dpi=220)
plt.close(fig)

# Figure 5: compact ego influence graph.
G = nx.DiGraph()
G.add_node("Sailor Shift", kind="sailor")
for wid in career_work_ids:
    wn = short(display(nodes[wid]), 22)
    G.add_node(wn, kind="work")
    G.add_edge("Sailor Shift", wn, kind="created")
for pid, _ in influence_people.most_common(7):
    pn = short(display(nodes[pid]), 22)
    G.add_node(pn, kind="up")
    for item in upstream:
        if item["target"] == pid:
            G.add_edge(pn, short(item["work_name"], 22), kind="influenced")
for pid, _ in collab.most_common(7):
    pn = short(display(nodes[pid]), 22)
    G.add_node(pn, kind="collab")
    G.add_edge(pn, "Sailor Shift", kind="collab")
for pid, _ in downstream_people.most_common(7):
    pn = short(display(nodes[pid]), 22)
    G.add_node(pn, kind="down")
    G.add_edge("Sailor Shift", pn, kind="influences")

pos = nx.spring_layout(G, seed=7, k=1.1)
kind_color = {"sailor": "#111827", "work": "#177e89", "up": "#2d6a4f", "collab": "#6a4c93", "down": "#d95d39"}
fig, ax = plt.subplots(figsize=(10, 7))
for kind, color in kind_color.items():
    ns = [n for n, d in G.nodes(data=True) if d["kind"] == kind]
    nx.draw_networkx_nodes(G, pos, nodelist=ns, node_color=color, node_size=700 if kind == "sailor" else 450, alpha=0.9, ax=ax)
nx.draw_networkx_edges(G, pos, arrows=True, arrowstyle="-|>", arrowsize=10, edge_color="#9ca3af", width=1.1, alpha=0.75, ax=ax)
nx.draw_networkx_labels(G, pos, font_size=7, font_color="#111", ax=ax)
ax.set_title("Sailor Shift ego network: influences, collaborators, and influenced artists")
ax.axis("off")
fig.tight_layout()
fig.savefig(OUT / "q1_fig5_ego_network.png", dpi=220)
plt.close(fig)

print(ROOT / "analysis" / "q1_summary.txt")
print(OUT)
