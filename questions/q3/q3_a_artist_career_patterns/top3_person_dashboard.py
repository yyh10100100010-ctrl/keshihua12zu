import json
import os
from collections import Counter, defaultdict

import plotly.graph_objects as go
import plotly.io as pio

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TOP3_FILE = os.path.join(BASE_DIR, 'top3_person_interactive_data.json')
CANDIDATES_FILE = os.path.join(BASE_DIR, 'exclude_top3_remain97_person_data.json')
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')
os.makedirs(OUTPUT_DIR, exist_ok=True)
OUTPUT_HTML = os.path.join(OUTPUT_DIR, 'top3_person_dashboard.html')

YEAR_MIN = 2023
YEAR_MAX = 2040
GROUP_PERIODS = {
    'Ivy Echos': (2023, 2026),
}

ROLE_WEIGHTS = {
    'PerformerOf': 1.3,
    'ProducerOf': 1.0,
    'ComposerOf': 0.9,
    'LyricistOf': 0.9,
    'DirectlySamples': 0.35,
    'InStyleOf': 0.35,
    'LyricalReferenceTo': 0.35,
}


def load_json(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def build_year_metrics(person):
    yearly = {year: [] for year in range(YEAR_MIN, YEAR_MAX + 1)}
    for work in person['careerWorks']:
        year = work.get('year')
        if isinstance(year, int) and YEAR_MIN <= year <= YEAR_MAX:
            yearly[year].append(work)

    popularity = []
    influence = []
    for year in range(YEAR_MIN, YEAR_MAX + 1):
        works = yearly[year]
        pop = 0.0
        inf = 0.0
        for w in works:
            if w.get('notable'):
                pop += 1.0
                inf += 0.8
            for role in w.get('roles', []):
                pop += ROLE_WEIGHTS.get(role, 0.3)
            pop += 0.2 * len(w.get('roles', []))
            inf += w.get('downstreamCount', 0) * 1.5
            inf += w.get('upstreamCount', 0) * 0.3
        popularity.append(round(pop, 2))
        influence.append(round(inf, 2))
    return list(range(YEAR_MIN, YEAR_MAX + 1)), popularity, influence


def build_event_list(person, max_events=6):
    events = []
    for work in person['careerWorks']:
        year = work.get('year')
        if not isinstance(year, int):
            continue
        score = (
            work.get('downstreamCount', 0) * 2
            + int(bool(work.get('notable'))) * 20
            + (5 if work.get('genre') == 'Oceanus Folk' else 0)
            + len(work.get('roles', [])) * 2
        )
        label = f"{work.get('name')} ({work.get('type')})"
        if work.get('genre'):
            label += f" - {work['genre']}"
        if work.get('notable'):
            label += ' ★'
        events.append({'year': year, 'label': label, 'score': score, 'work': work})

    events.sort(key=lambda e: (e['year'], -e['score']))
    selected = []
    used_years = set()
    for event in reversed(events):
        if len(selected) >= max_events:
            break
        if event['year'] in used_years and len(selected) > 0:
            continue
        selected.append(event)
        used_years.add(event['year'])
    selected.sort(key=lambda e: e['year'])
    return selected


def build_genre_radar(person, categories):
    counts = Counter()
    for work in person['careerWorks']:
        genre = work.get('genre') or 'Unknown'
        counts[genre] += 1
    values = [counts.get(cat, 0) for cat in categories]
    return values


def build_network_by_year(persons, year):
    artists = [p['name'] for p in persons]
    artist_nodes = [{'id': name, 'x': 0, 'y': idx * 2, 'label': name, 'type': 'artist'} for idx, name in enumerate(artists)]
    work_nodes = []
    genre_nodes = {}
    edges = []

    y_cursor = 0
    for p_idx, person in enumerate(persons):
        for work in person['careerWorks']:
            if work.get('year') != year:
                continue
            node_id = f"work-{person['name']}-{work['id']}"
            work_nodes.append({'id': node_id, 'x': 1, 'y': y_cursor, 'label': work['name'], 'type': 'work', 'genre': work.get('genre')})
            edges.append({'source': person['name'], 'target': node_id})
            genre_name = work.get('genre') or 'Unknown Genre'
            if genre_name not in genre_nodes:
                genre_nodes[genre_name] = {'id': f'genre-{genre_name}', 'x': 2, 'y': len(genre_nodes) * 2, 'label': genre_name, 'type': 'genre'}
            edges.append({'source': node_id, 'target': genre_nodes[genre_name]['id']})
            y_cursor += 1

    group_nodes = []
    for person in persons:
        for group in person.get('group', []):
            period = GROUP_PERIODS.get(group)
            if not period:
                continue
            if period[0] <= year <= period[1]:
                node_id = f'group-{group}'
                if node_id not in {n['id'] for n in work_nodes + artist_nodes + list(group_nodes)}:
                    group_nodes.append({'id': node_id, 'x': -0.5, 'y': len(group_nodes) * 2, 'label': group, 'type': 'group'})
                edges.append({'source': person['name'], 'target': node_id})

    nodes = artist_nodes + work_nodes + list(genre_nodes.values()) + group_nodes
    return nodes, edges


def build_candidate_scores(candidates):
    rows = []
    for person in candidates:
        works = person['careerWorks']
        total_down = sum(w.get('downstreamCount', 0) for w in works)
        total_notable = sum(1 for w in works if w.get('notable'))
        recent = sum(1 for w in works if isinstance(w.get('year'), int) and w['year'] >= 2025)
        genres = len({w.get('genre') for w in works if w.get('genre')})
        roles = len({r for w in works for r in w.get('roles', [])})
        oceanus = sum(1 for w in works if w.get('genre') == 'Oceanus Folk')
        last_year = max((w.get('year') for w in works if isinstance(w.get('year'), int)), default=0)
        rows.append({
            'person': person,
            'total_down': total_down,
            'total_notable': total_notable,
            'recent': recent,
            'genres': genres,
            'roles': roles,
            'oceanus': oceanus,
            'last_year': last_year,
        })

    def normalize(values):
        mn = min(values)
        mx = max(values)
        if mx == mn:
            return [1.0 for _ in values]
        return [(v - mn) / (mx - mn) for v in values]

    for key in ('total_down', 'total_notable', 'recent', 'genres', 'roles', 'last_year'):
        values = normalize([row[key] for row in rows])
        for row, val in zip(rows, values):
            row[f'{key}_norm'] = val

    for row in rows:
        row['score'] = (
            0.30 * row['total_down_norm']
            + 0.22 * row['total_notable_norm']
            + 0.18 * row['recent_norm']
            + 0.12 * row['genres_norm']
            + 0.10 * row['roles_norm']
            + 0.05 * row['last_year_norm']
            + 0.03 * (1.0 if row['oceanus'] > 0 else 0.0)
        )
    rows.sort(key=lambda r: r['score'], reverse=True)
    return rows


def build_summary_html(top_predictions):
    items = ''
    for idx, row in enumerate(top_predictions, start=1):
        person = row['person']
        items += f"<h3>{idx}. {person['name']}</h3>"
        items += '<ul>'
        items += f"<li>综合得分：{row['score']:.3f}</li>"
        items += f"<li>代表作品数量：{len(person['careerWorks'])}</li>"
        items += f"<li>重要作品影响力总和：{row['total_down']}</li>"
        items += f"<li>2025 年及之后作品数量：{row['recent']}</li>"
        items += f"<li>曲风多样性：{row['genres']} 个类别，角色类型：{row['roles']} 种</li>"
        if row['oceanus'] > 0:
            items += f"<li>已有 Oceanus Folk 作品：{row['oceanus']} 首</li>"
        if row['last_year']:
            items += f"<li>最新作品年份：{row['last_year']}</li>"
        items += '</ul>'
        items += '<p>预测理由：基于该艺人的影响力扩散、近年作品活跃度、曲风多样性与 Oceanus Folk 关联性，判断其最有可能成为未来 5 年内的 Oceanus Folk 新星。</p>'
    return f"<div><h2>未来 5 年潜力新星预测</h2>{items}</div>"


def build_dashboard_html(figs, summary_html):
    charts_html = ''.join(f"<section style='margin-bottom:36px;'><h2>{title}</h2>{fig_html}</section>" for title, fig_html in figs)
    return f"""<!DOCTYPE html>
<html lang='zh'>
<head>
  <meta charset='utf-8' />
  <title>Sailor Shift Top3 Career Dashboard</title>
  <script src='https://cdn.plot.ly/plotly-latest.min.js'></script>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 24px; background:#f8f8f8; }}
    h1 {{ margin-bottom: 8px; }}
    section {{ background: #fff; padding: 18px; border-radius: 12px; box-shadow: 0 10px 24px rgba(0,0,0,0.08); }}
    .summary {{ margin-bottom: 24px; }}
    ul {{ margin-top: 4px; margin-bottom: 12px; }}
  </style>
</head>
<body>
  <h1>Oceanus Folk Rising Stars：Top 3 艺人职业可视化</h1>
  <p>可交互板块基于 <code>top3_person_interactive_data.json</code> 和预测基于 <code>exclude_top3_remain97_person_data.json</code>。</p>
  <div class='summary'>{summary_html}</div>
  {charts_html}
</body>
</html>"""


def main():
    top3 = load_json(TOP3_FILE)['topPersons']
    candidates = load_json(CANDIDATES_FILE)['topPersons']

    years = list(range(YEAR_MIN, YEAR_MAX + 1))
    fig_pop_inf = go.Figure()
    for person in top3:
        x, pop, inf = build_year_metrics(person)
        fig_pop_inf.add_trace(go.Scatter(x=x, y=pop, mode='lines+markers', name=f"{person['name']} 人气", line=dict(width=3)))
        fig_pop_inf.add_trace(go.Scatter(x=x, y=inf, mode='lines+markers', name=f"{person['name']} 影响力", line=dict(dash='dash')))
    fig_pop_inf.update_layout(
        title='2023-2040 年度人气与影响力趋势（代理指标）',
        xaxis_title='年份',
        yaxis_title='指数',
        legend_title='指标',
        template='plotly_white',
        hovermode='x unified'
    )

    timeline_traces = []
    names = []
    for idx, person in enumerate(top3):
        events = build_event_list(person, max_events=7)
        names.append(person['name'])
        timeline_traces.append(go.Scatter(
            x=[e['year'] for e in events],
            y=[person['name']] * len(events),
            mode='markers+text',
            text=[e['label'] for e in events],
            textposition='top center',
            marker=dict(size=14),
            hovertemplate='%{text}<br>年份 %{x}'
        ))
    fig_timeline = go.Figure(timeline_traces)
    fig_timeline.update_layout(
        title='三位艺人生涯关键事件时间线',
        xaxis=dict(title='年份', tickmode='linear', dtick=1),
        yaxis=dict(title='艺人', tickvals=names),
        template='plotly_white',
        height=450,
    )

    all_genres = sorted({w.get('genre') or 'Unknown' for person in top3 for w in person['careerWorks']})
    fig_radar = go.Figure()
    for person in top3:
        values = build_genre_radar(person, all_genres)
        fig_radar.add_trace(go.Scatterpolar(r=values + [values[0]], theta=all_genres + [all_genres[0]], fill='toself', name=person['name']))
    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, tickfont=dict(size=10))),
        title='三位艺人曲风分布雷达图',
        template='plotly_white',
        height=520,
    )

    fig_network = go.Figure()
    year_trace_indices = []
    for idx, year in enumerate(years):
        nodes, edges = build_network_by_year(top3, year)
        if not nodes:
            if idx == 0:
                fig_network.add_trace(go.Scatter(x=[0], y=[0], mode='markers', marker=dict(size=1, color='white'), visible=True))
                year_trace_indices.append([0])
            else:
                fig_network.add_trace(go.Scatter(x=[0], y=[0], mode='markers', marker=dict(size=1, color='white'), visible=False))
                year_trace_indices.append([len(fig_network.data) - 1])
            continue

        trace_indices = []
        edge_x = []
        edge_y = []
        for edge in edges:
            src = next(n for n in nodes if n['id'] == edge['source'])
            dst = next(n for n in nodes if n['id'] == edge['target'])
            edge_x += [src['x'], dst['x'], None]
            edge_y += [src['y'], dst['y'], None]
        edge_trace = go.Scatter(x=edge_x, y=edge_y, mode='lines', line=dict(width=1, color='#888'), hoverinfo='none', visible=(idx == 0))
        fig_network.add_trace(edge_trace)
        trace_indices.append(len(fig_network.data) - 1)

        for ttype, color, size in [('artist', '#1f77b4', 18), ('group', '#ff7f0e', 16), ('work', '#2ca02c', 12), ('genre', '#d62728', 14)]:
            nodes_of_type = [n for n in nodes if n['type'] == ttype]
            if not nodes_of_type:
                continue
            fig_network.add_trace(go.Scatter(
                x=[n['x'] for n in nodes_of_type],
                y=[n['y'] for n in nodes_of_type],
                mode='markers+text',
                marker=dict(size=size, color=color),
                text=[n['label'] for n in nodes_of_type],
                textposition='middle right' if ttype != 'genre' else 'middle left',
                hovertemplate='%{text}',
                visible=(idx == 0)
            ))
            trace_indices.append(len(fig_network.data) - 1)

        year_trace_indices.append(trace_indices)

    year_buttons = []
    for idx, year in enumerate(years):
        visibility = [False] * len(fig_network.data)
        for trace_idx in year_trace_indices[idx]:
            visibility[trace_idx] = True
        year_buttons.append(dict(
            label=str(year),
            method='update',
            args=[{'visible': visibility}, {'title': f'合作网络：{year}'}]
        ))

    if len(fig_network.data) == 0:
        fig_network.add_trace(go.Scatter(x=[0], y=[0], mode='markers', marker=dict(size=1, color='white')))
    fig_network.update_layout(
        title=f'按年份切换的合作网络图（{YEAR_MIN}-{YEAR_MAX}）',
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
        showlegend=False,
        template='plotly_white',
        updatemenus=[dict(active=0, buttons=year_buttons, x=0.0, y=1.15, xanchor='left', direction='down')],
        height=600,
    )

    candidate_rows = build_candidate_scores(candidates)
    top3_preds = candidate_rows[:3]
    summary_html = build_summary_html(top3_preds)

    figs = [
        ('双轴折线：人气与影响力', pio.to_html(fig_pop_inf, full_html=False, include_plotlyjs=False)),
        ('生涯关键事件时间轴', pio.to_html(fig_timeline, full_html=False, include_plotlyjs=False)),
        ('曲风变化雷达图', pio.to_html(fig_radar, full_html=False, include_plotlyjs=False)),
        ('分年份可切换合作网络图', pio.to_html(fig_network, full_html=False, include_plotlyjs=False)),
    ]

    html = build_dashboard_html(figs, summary_html)
    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'已生成仪表盘：{OUTPUT_HTML}')
    print('预测前三：')
    for row in top3_preds:
        print(f"{row['person']['name']} - score {row['score']:.3f}")


if __name__ == '__main__':
    main()
