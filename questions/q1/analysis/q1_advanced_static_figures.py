import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import networkx as nx
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "analysis" / "q1_interactive_data.json").read_text(encoding="utf-8"))
OUT = ROOT / "outputs" / "paper_figures"
OUT.mkdir(exist_ok=True)

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "figure.facecolor": "#fbfbfd",
        "axes.facecolor": "#fbfbfd",
        "axes.edgecolor": "#d8dee9",
        "axes.labelcolor": "#273142",
        "xtick.color": "#4b5563",
        "ytick.color": "#4b5563",
        "axes.titleweight": "bold",
        "axes.titlesize": 15,
    }
)

PALETTE = {
    "navy": "#1f3a5f",
    "teal": "#168aad",
    "green": "#2d6a4f",
    "gold": "#c58b1b",
    "coral": "#d95d39",
    "violet": "#6d5dfc",
    "magenta": "#c44569",
    "gray": "#6b7280",
    "light": "#edf2f7",
    "ink": "#111827",
}

GENRE_COLORS = {
    "Oceanus Folk": "#168aad",
    "Synthpop": "#6d5dfc",
    "Indie Pop": "#c44569",
    "Avant-Garde Folk": "#2d6a4f",
    "Post-Apocalyptic Folk": "#d95d39",
    "Lo-Fi Electronica": "#52616b",
    "Jazz Surf Rock": "#c58b1b",
    "Indie Rock": "#4059ad",
    "Alternative Rock": "#6f4e7c",
    "Dream Pop": "#ef7b45",
    "Indie Folk": "#477998",
    "Americana": "#8a5a44",
    "Synthwave": "#7b2cbf",
}


def color_for(name):
    if name in GENRE_COLORS:
        return GENRE_COLORS[name]
    colors = list(GENRE_COLORS.values())
    return colors[sum(ord(c) for c in str(name)) % len(colors)]


def short(text, n=26):
    text = str(text)
    return text if len(text) <= n else text[: n - 1] + "…"


def clean_axes(ax, grid="x"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis=grid, color="#d8dee9", linewidth=0.8, alpha=0.65)
    ax.set_axisbelow(True)


def annotate_panel(ax, title, subtitle):
    ax.set_title(title, loc="left", pad=16)
    ax.text(0, 1.015, subtitle, transform=ax.transAxes, ha="left", va="bottom", color="#6b7280", fontsize=9.2)


works = sorted(DATA["careerWorks"], key=lambda w: (w["year"] or 9999, w["name"]))
upstream = DATA["upstream"]
collaborators = DATA["collaborators"]
actor_works = DATA["actorWorks"]
downstream_genres = DATA["downstreamGenres"]
direct_actors = DATA["directlyInfluencedActors"]


# Figure 1: career arc with dual evidence tracks.
years = sorted({w["year"] for w in works if w["year"]})
work_counts = Counter(w["year"] for w in works if w["year"])
up_counts = Counter()
down_counts = Counter()
for w in works:
    if w["year"]:
        up_counts[w["year"]] += w["upstreamCount"]
        down_counts[w["year"]] += w["downstreamCount"]

fig, (ax, ax2) = plt.subplots(2, 1, figsize=(13, 7.6), gridspec_kw={"height_ratios": [2.4, 1]}, sharex=True)
annotate_panel(ax, "Career Arc and Evidence Density", "Each point is a Sailor-related work; marker size encodes upstream plus downstream evidence links.")
for idx, w in enumerate(works):
    y = 0.95 + (idx % 5) * 0.18
    evidence = w["upstreamCount"] + w["downstreamCount"] + len(w["roles"])
    marker = "D" if w["type"] == "Album" else "o"
    ax.scatter(
        w["year"],
        y,
        s=85 + evidence * 85,
        marker=marker,
        color=color_for(w["genre"]),
        edgecolor="white",
        linewidth=1.2,
        alpha=0.92,
        zorder=3,
    )
    label_names = {
        "The Kelp Forest Canticles",
        "Tidal Pop Waves",
        "Neon Heartbeat",
        "Moon Over the Tide",
        "Oceanbound",
        "Echoes of the Deep",
        "Electric Reverie",
    }
    if w["name"] in label_names or evidence >= 6:
        ax.text(w["year"], y + 0.16, short(w["name"], 23), ha="center", va="bottom", fontsize=8, color=PALETTE["ink"])
ax.set_ylim(0.72, 1.95)
ax.set_yticks([])
ax.set_ylabel("Sailor catalog")
clean_axes(ax)

x = np.array(years)
ax2.bar(x - 0.23, [work_counts[y] for y in years], width=0.22, color=PALETTE["teal"], label="works")
ax2.bar(x, [up_counts[y] for y in years], width=0.22, color=PALETTE["green"], label="upstream links")
ax2.bar(x + 0.23, [down_counts[y] for y in years], width=0.22, color=PALETTE["coral"], label="downstream links")
ax2.set_ylabel("count")
ax2.set_xlabel("year")
ax2.legend(ncol=3, frameon=False, loc="upper left")
clean_axes(ax2, grid="y")
fig.tight_layout()
fig.savefig(OUT / "fig1_career_arc.png", dpi=260)
plt.close(fig)


# Figure 2: influence flow from upstream genres through Sailor to downstream genres.
up_genres = Counter(u["targetGenre"] or "Unknown" for u in upstream if u["targetType"] in {"Song", "Album"})
down_genres = Counter({g["genre"]: g["count"] for g in downstream_genres})
left = up_genres.most_common(7)
right = down_genres.most_common(7)
fig, ax = plt.subplots(figsize=(13, 8))
annotate_panel(ax, "Influence Flow", "Left: genres Sailor draws from. Right: genres reached by directly influenced artists.")
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

def block_positions(items, x, top=0.86, gap=0.025, scale=0.028):
    positions = []
    y = top
    for name, count in items:
        h = max(0.045, count * scale)
        positions.append((name, count, x, y - h / 2, h))
        y -= h + gap
    return positions

left_pos = block_positions(left, 0.08, top=0.78, scale=0.021)
right_pos = block_positions(right, 0.82, top=0.78, scale=0.014)
center = (0.5, 0.5)

ax.scatter([center[0]], [center[1]], s=4500, color=PALETTE["navy"], edgecolor="white", linewidth=2.5, zorder=5)
ax.text(center[0], center[1] + 0.02, "Sailor\nShift", ha="center", va="center", color="white", fontsize=19, weight="bold", zorder=6)
ax.text(center[0], center[1] - 0.105, "Oceanus Folk translator", ha="center", va="center", color="#dbeafe", fontsize=9, zorder=6)

for name, count, x0, y0, h in left_pos:
    rect = patches.FancyBboxPatch((x0, y0 - h / 2), 0.18, h, boxstyle="round,pad=0.008,rounding_size=0.012", linewidth=0, facecolor=color_for(name), alpha=0.88)
    ax.add_patch(rect)
    ax.text(x0 + 0.09, y0, f"{short(name, 20)}\n{count}", ha="center", va="center", color="white", fontsize=9, weight="bold")
    ax.add_patch(
        patches.FancyArrowPatch((x0 + 0.18, y0), (center[0] - 0.08, center[1]), arrowstyle="-|>", mutation_scale=12, linewidth=1.0 + count * 0.18, color=color_for(name), alpha=0.42, connectionstyle="arc3,rad=0.18")
    )

for name, count, x0, y0, h in right_pos:
    rect = patches.FancyBboxPatch((x0, y0 - h / 2), 0.18, h, boxstyle="round,pad=0.008,rounding_size=0.012", linewidth=0, facecolor=color_for(name), alpha=0.88)
    ax.add_patch(rect)
    ax.text(x0 + 0.09, y0, f"{short(name, 20)}\n{count}", ha="center", va="center", color="white", fontsize=9, weight="bold")
    ax.add_patch(
        patches.FancyArrowPatch((center[0] + 0.08, center[1]), (x0, y0), arrowstyle="-|>", mutation_scale=12, linewidth=1.0 + count * 0.16, color=color_for(name), alpha=0.42, connectionstyle="arc3,rad=-0.18")
    )

fig.tight_layout()
fig.savefig(OUT / "fig2_influence_flow.png", dpi=260)
plt.close(fig)


# Figure 3: collaborator role matrix.
roles = ["PerformerOf", "ComposerOf", "LyricistOf", "ProducerOf", "RecordedBy", "DistributedBy"]
top_collabs = collaborators[:16]
matrix = np.array([[c["roles"].get(role, 0) for role in roles] for c in top_collabs])
fig, ax = plt.subplots(figsize=(10.8, 7.2))
annotate_panel(ax, "Collaboration Role Matrix", "Repeated credits reveal a stable production circle rather than one-off partnerships.")
im = ax.imshow(matrix, cmap="YlGnBu", aspect="auto")
ax.set_yticks(range(len(top_collabs)))
ax.set_yticklabels([short(c["name"], 28) for c in top_collabs])
ax.set_xticks(range(len(roles)))
ax.set_xticklabels([r.replace("Of", "").replace("By", "") for r in roles], rotation=35, ha="right")
for i in range(matrix.shape[0]):
    for j in range(matrix.shape[1]):
        if matrix[i, j] > 0:
            ax.text(j, i, str(matrix[i, j]), ha="center", va="center", color="#0f172a", fontsize=9, weight="bold")
cbar = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
cbar.set_label("credit count")
for spine in ax.spines.values():
    spine.set_visible(False)
fig.tight_layout()
fig.savefig(OUT / "fig3_collaboration_matrix.png", dpi=260)
plt.close(fig)


# Figure 4: downstream genre-year heatmap.
genre_year = defaultdict(Counter)
for row in actor_works:
    if row["genre"] and row["year"]:
        genre_year[row["genre"]][row["year"]] += 1
genres = [g for g, _ in Counter(row["genre"] for row in actor_works if row["genre"]).most_common(10)]
dyears = sorted({row["year"] for row in actor_works if row["year"]})
heat = np.array([[genre_year[g][y] for y in dyears] for g in genres])

fig, ax = plt.subplots(figsize=(12, 6.6))
annotate_panel(ax, "Downstream Genre-Year Heatmap", "Follow-on catalogs show where Sailor's vocabulary travels after direct influence.")
im = ax.imshow(heat, cmap="magma_r", aspect="auto")
ax.set_yticks(range(len(genres)))
ax.set_yticklabels(genres)
ax.set_xticks(range(len(dyears)))
ax.set_xticklabels(dyears, rotation=45, ha="right")
for i in range(heat.shape[0]):
    for j in range(heat.shape[1]):
        if heat[i, j] > 0:
            ax.text(j, i, str(heat[i, j]), ha="center", va="center", color="#111827", fontsize=8, weight="bold")
cbar = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
cbar.set_label("works")
for spine in ax.spines.values():
    spine.set_visible(False)
fig.tight_layout()
fig.savefig(OUT / "fig4_downstream_heatmap.png", dpi=260)
plt.close(fig)


# Figure 5: layered ego network.
G = nx.DiGraph()
G.add_node("Sailor Shift", layer=0, kind="sailor")
for u in DATA["topInfluencers"][:8]:
    G.add_node(short(u["name"], 23), layer=-1, kind="up", weight=u["count"])
    G.add_edge(short(u["name"], 23), "Sailor Shift")
for c in top_collabs[:8]:
    G.add_node(short(c["name"], 23), layer=0, kind="collab", weight=c["count"])
    G.add_edge(short(c["name"], 23), "Sailor Shift")
for d in direct_actors:
    G.add_node(short(d["name"], 23), layer=1, kind="down", weight=1)
    G.add_edge("Sailor Shift", short(d["name"], 23))

pos = {}
layers = {-1: [n for n, a in G.nodes(data=True) if a["layer"] == -1], 0: [n for n, a in G.nodes(data=True) if a["layer"] == 0 and n != "Sailor Shift"], 1: [n for n, a in G.nodes(data=True) if a["layer"] == 1]}
pos["Sailor Shift"] = (0, 0)
for layer, nodes in layers.items():
    x = layer * 3.2
    ys = np.linspace(2.5, -2.5, len(nodes)) if nodes else []
    for n, y in zip(nodes, ys):
        pos[n] = (x, y)

fig, ax = plt.subplots(figsize=(13, 7.6))
annotate_panel(ax, "Layered Ego Network", "Upstream sources feed Sailor; collaborators stabilize production; downstream actors carry the influence onward.")
kind_color = {"sailor": PALETTE["navy"], "up": PALETTE["green"], "collab": PALETTE["violet"], "down": PALETTE["coral"]}
for kind, color in kind_color.items():
    nodes = [n for n, a in G.nodes(data=True) if a["kind"] == kind]
    sizes = [2400 if kind == "sailor" else 380 + G.nodes[n].get("weight", 1) * 120 for n in nodes]
    nx.draw_networkx_nodes(G, pos, nodelist=nodes, node_color=color, node_size=sizes, edgecolors="white", linewidths=1.5, alpha=0.95, ax=ax)
nx.draw_networkx_edges(G, pos, edge_color="#9aa4b2", arrows=True, arrowsize=13, width=1.25, alpha=0.68, ax=ax)
label_pos = {n: (x, y) for n, (x, y) in pos.items()}
label_pos["Sailor Shift"] = (0, -0.08)
nx.draw_networkx_labels(G, pos, labels={n: n for n in G.nodes if n != "Sailor Shift"}, font_size=8, font_color="#111827", ax=ax)
nx.draw_networkx_labels(G, label_pos, labels={"Sailor Shift": "Sailor Shift"}, font_size=8, font_color="white", ax=ax)
ax.text(-3.2, 3.0, "upstream", ha="center", color=PALETTE["green"], fontsize=11, weight="bold")
ax.text(0, 3.0, "collaboration core", ha="center", color=PALETTE["violet"], fontsize=11, weight="bold")
ax.text(3.2, 3.0, "downstream", ha="center", color=PALETTE["coral"], fontsize=11, weight="bold")
ax.set_xlim(-4.2, 4.2)
ax.set_ylim(-3.2, 3.3)
ax.axis("off")
fig.tight_layout()
fig.savefig(OUT / "fig5_layered_ego_network.png", dpi=260)
plt.close(fig)

print(f"wrote {OUT}")
