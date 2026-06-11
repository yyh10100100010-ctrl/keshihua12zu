import json
import csv
import os
from collections import Counter


def load_graph(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def main():
    base = os.path.dirname(__file__)
    json_path = os.path.join(base, 'MC1_graph.json')
    out_path = os.path.join(base, 'source_person_counts.csv')

    data = load_graph(json_path)
    nodes = data.get('nodes', [])
    # links can be 'links' or 'edges'
    links = data.get('links') or data.get('edges') or []

    id_to_node = {}
    for n in nodes:
        # some nodes may use string ids, keep as-is
        id_to_node[n.get('id')] = n



    counter = Counter()
    for l in links:
        # 处理 source
        src = l.get('source')
        try:
            src_id = int(src)
        except Exception:
            src_id = src
        src_node = id_to_node.get(src_id)
        if src_node and src_node.get('Node Type') == 'Person':
            counter[src_id] += 1

        # 新增处理 target
        tgt = l.get('target')
        try:
            tgt_id = int(tgt)
        except Exception:
            tgt_id = tgt
        tgt_node = id_to_node.get(tgt_id)
        if tgt_node and tgt_node.get('Node Type') == 'Person':
            counter[tgt_id] += 1

    rows = []
    for src_id, cnt in counter.items():
        node = id_to_node.get(src_id, {})
        name = node.get('name') or node.get('stage_name') or str(src_id)
        rows.append({'name': name, 'count': cnt})

    rows.sort(key=lambda r: r['count'], reverse=True)

    with open(out_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['name', 'count'])
        writer.writeheader()
        writer.writerows(rows)

    print(f'Wrote {len(rows)} rows to {out_path}')


if __name__ == '__main__':
    main()
