import csv
import json
import os
from collections import defaultdict


CSV_FILE = 'source_person_counts.csv'
GRAPH_FILE = 'MC1_graph.json'
OUTPUT_FILE = 'exclude_top3_remain97_person_data.json'
TOTAL_TOP = 100    # 总共取前100
SKIP_TOP = 3       # 跳过前3名，取后面
ROLE_EDGE_TYPES = {'PerformerOf', 'LyricistOf', 'ComposerOf', 'ProducerOf'}


def load_graph(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def load_top_names(csv_path, total_top, skip_top):
    names_all = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if len(names_all) >= total_top:
                break
            name = row.get('name')
            if name:
                names_all.append(name.strip())
    # 跳过前skip_top个，取后面
    names = names_all[skip_top:]
    return names


def normalize_name(name):
    return name.strip().lower() if isinstance(name, str) else name


def year_from_node(node):
    for key in ('release_date', 'written_date', 'notoriety_date'):
        value = node.get(key)
        if value:
            try:
                return int(value)
            except Exception:
                try:
                    return int(value.split('-')[0])
                except Exception:
                    continue
    return None


def count_work_edges(work_id, links, person_id):
    upstream = 0
    downstream = 0
    for l in links:
        source = l.get('source')
        target = l.get('target')
        if source == work_id:
            downstream += 1
        if target == work_id and source != person_id:
            upstream += 1
    return upstream, downstream


def node_type(data, node_id):
    node = data.get(node_id)
    return node.get('Node Type') if node else None


def build_person_entry(person_node, links, node_index):
    person_id = person_node['id']
    person_entry = {
        'id': person_id,
        'name': person_node.get('name') or person_node.get('stage_name') or '',
        'group': [],
        'careerWorks': []
    }

    work_roles = defaultdict(set)
    work_edges = defaultdict(list)
    for l in links:
        if l.get('source') != person_id:
            continue
        edge_type = l.get('Edge Type') or l.get('type') or l.get('label')
        target_id = l.get('target')
        if edge_type == 'MemberOf':
            target_node = node_index.get(target_id)
            if target_node:
                person_entry['group'].append(target_node.get('name') or target_node.get('stage_name') or '')
            continue

        if target_id is None:
            continue
        work_roles[target_id].add(edge_type)
        work_edges[target_id].append(edge_type)

    for work_id, roles in sorted(work_roles.items()):
        work_node = node_index.get(work_id)
        if not work_node:
            continue
        work_entry = {
            'id': work_id,
            'name': work_node.get('name') or work_node.get('title') or '',
            'type': work_node.get('Node Type'),
            'year': year_from_node(work_node),
            'genre': work_node.get('genre'),
            'notable': bool(work_node.get('notable')),
            'roles': sorted(role for role in roles if role),
            'upstreamCount': 0,
            'downstreamCount': 0,
        }
        work_entry['upstreamCount'], work_entry['downstreamCount'] = count_work_edges(work_id, links, person_id)
        person_entry['careerWorks'].append(work_entry)

    # Keep deterministic order by year then name
    person_entry['careerWorks'].sort(key=lambda x: ((x['year'] or 0), x['name']))
    person_entry['group'] = sorted(set([g for g in person_entry['group'] if g]))
    return person_entry


def main():
    base = os.path.dirname(__file__)
    csv_path = os.path.join(base, CSV_FILE)
    graph_path = os.path.join(base, GRAPH_FILE)
    out_dir = os.path.join(base, 'output')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_FILE)

    # 读取前100，舍弃前3，取余下97
    top_names = load_top_names(csv_path, TOTAL_TOP, SKIP_TOP)
    if not top_names:
        raise SystemExit('No names found after skipping top3 in CSV')

    graph = load_graph(graph_path)
    nodes = graph.get('nodes', [])
    links = graph.get('links', [])
    node_index = {n['id']: n for n in nodes}

    name_to_person = {}
    for n in nodes:
        if n.get('Node Type') == 'Person':
            if 'name' in n and n['name']:
                name_to_person[normalize_name(n['name'])] = n
            if 'stage_name' in n and n['stage_name']:
                name_to_person[normalize_name(n['stage_name'])] = n

    top_person_entries = []
    for name in top_names:
        person = name_to_person.get(normalize_name(name))
        if not person:
            # fallback: partial match by name
            for n in nodes:
                if n.get('Node Type') == 'Person' and n.get('name') and normalize_name(name) in normalize_name(n['name']):
                    person = n
                    break
        if not person:
            raise SystemExit(f'Person not found: {name}')
        top_person_entries.append(build_person_entry(person, links, node_index))

    result = {'topPersons': top_person_entries}
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f'Wrote {len(top_person_entries)} persons (top100 exclude top3) to {out_path}')


if __name__ == '__main__':
    main()
