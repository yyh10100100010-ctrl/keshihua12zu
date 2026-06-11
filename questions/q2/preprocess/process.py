import json
import csv
from collections import defaultdict
from datetime import datetime

class GraphDataProcessor:
    def __init__(self, input_file):
        self.input_file = input_file
        self.data = None
        self.nodes = {}
        self.edges = []
        self.node_type_index = {
            'Album': [],
            'MusicalGroup': [],
            'Person': [],
            'RecordLabel': [],
            'Song': []
        }
    
    def load_data(self):
        with open(self.input_file, 'r', encoding='utf-8') as f:
            self.data = json.load(f)
        
        for node in self.data['nodes']:
            node_id = node['id']
            self.nodes[node_id] = node
            node_type = node['Node Type']
            if node_type in self.node_type_index:
                self.node_type_index[node_type].append(node_id)
        
        self.edges = self.data.get('links', [])
        print(f"Loaded {len(self.nodes)} nodes and {len(self.edges)} edges")
    
    def get_node_by_id(self, node_id):
        return self.nodes.get(node_id, None)
    
    def get_nodes_by_type(self, node_type):
        return [self.nodes[node_id] for node_id in self.node_type_index.get(node_type, [])]
    
    def analyze_oceanus_folk_influence(self):
        oceanus_songs = []
        for song in self.get_nodes_by_type('Song'):
            if song.get('genre') == 'Oceanus Folk':
                oceanus_songs.append(song)
        print(f"Found {len(oceanus_songs)} Oceanus Folk songs")
        
        influence_edges = []
        for edge in self.edges:
            if edge['Edge Type'] in ['InStyleOf', 'DirectlySamples', 'CoverOf', 'InterpolatesFrom', 'LyricalReferenceTo']:
                source_node = self.get_node_by_id(edge['source'])
                target_node = self.get_node_by_id(edge['target'])
                if target_node and target_node.get('genre') == 'Oceanus Folk':
                    influence_edges.append({
                        'source': source_node,
                        'target': target_node,
                        'edge_type': edge['Edge Type']
                    })
        print(f"Found {len(influence_edges)} edges where other songs are influenced by Oceanus Folk")
        
        return oceanus_songs, influence_edges
    
    def get_influence_by_year(self):
        influence_by_year = defaultdict(list)
        for edge in self.edges:
            if edge['Edge Type'] in ['InStyleOf', 'DirectlySamples', 'CoverOf', 'InterpolatesFrom']:
                target_node = self.get_node_by_id(edge['target'])
                source_node = self.get_node_by_id(edge['source'])
                
                if target_node and target_node.get('genre') == 'Oceanus Folk':
                    year = source_node.get('release_date', 'Unknown')
                    if year.isdigit():
                        influence_by_year[int(year)].append({
                            'source': source_node,
                            'target': target_node,
                            'edge_type': edge['Edge Type']
                        })
        
        return dict(sorted(influence_by_year.items()))
    
    def get_genre_influence_network(self):
        genre_connections = defaultdict(lambda: defaultdict(int))
        
        for edge in self.edges:
            if edge['Edge Type'] in ['InStyleOf', 'DirectlySamples', 'CoverOf', 'InterpolatesFrom']:
                source_node = self.get_node_by_id(edge['source'])
                target_node = self.get_node_by_id(edge['target'])
                
                if source_node and target_node:
                    source_genre = source_node.get('genre', 'Unknown')
                    target_genre = target_node.get('genre', 'Unknown')
                    
                    if target_genre == 'Oceanus Folk':
                        genre_connections[source_genre]['incoming_from_oceanus'] += 1
                    elif source_genre == 'Oceanus Folk':
                        genre_connections[target_genre]['outgoing_to'] += 1
                    else:
                        genre_connections[source_genre][target_genre] += 1
        
        return genre_connections
    
    def get_artist_influence(self):
        artist_influence = defaultdict(lambda: {'influenced_by_oceanus': 0, 'influenced_oceanus': 0})
        
        for edge in self.edges:
            if edge['Edge Type'] in ['InStyleOf', 'DirectlySamples', 'CoverOf', 'InterpolatesFrom']:
                source_node = self.get_node_by_id(edge['source'])
                target_node = self.get_node_by_id(edge['target'])
                
                if source_node and target_node:
                    if target_node.get('genre') == 'Oceanus Folk':
                        source_artists = self._get_artists_for_node(source_node)
                        for artist in source_artists:
                            artist_influence[artist]['influenced_by_oceanus'] += 1
                    elif source_node.get('genre') == 'Oceanus Folk':
                        target_artists = self._get_artists_for_node(target_node)
                        for artist in target_artists:
                            artist_influence[artist]['influenced_oceanus'] += 1
        
        return dict(sorted(artist_influence.items(), key=lambda x: x[1]['influenced_by_oceanus'], reverse=True))
    
    def _get_artists_for_node(self, node):
        artists = []
        if node['Node Type'] == 'Person':
            artists.append(node.get('stage_name', node['name']))
        elif node['Node Type'] == 'Song':
            for edge in self.edges:
                if edge['target'] == node['id'] and edge['Edge Type'] in ['PerformerOf', 'ComposerOf', 'LyricistOf']:
                    artist_node = self.get_node_by_id(edge['source'])
                    if artist_node and artist_node['Node Type'] == 'Person':
                        artists.append(artist_node.get('stage_name', artist_node['name']))
        elif node['Node Type'] == 'Album':
            for edge in self.edges:
                if edge['target'] == node['id'] and edge['Edge Type'] == 'PerformerOf':
                    artist_node = self.get_node_by_id(edge['source'])
                    if artist_node:
                        artists.append(artist_node.get('stage_name', artist_node['name']))
        return list(set(artists))
    
    def get_sailor_shift_connections(self):
        sailor_id = None
        for node_id, node in self.nodes.items():
            if node.get('name') == 'Sailor Shift':
                sailor_id = node_id
                break
        
        if sailor_id is None:
            print("Sailor Shift not found in the data")
            return None
        
        connections = {
            'member_of': [],
            'performed': [],
            'composed': [],
            'produced': [],
            'influenced_by': [],
            'influenced': []
        }
        
        for edge in self.edges:
            if edge['source'] == sailor_id:
                target_node = self.get_node_by_id(edge['target'])
                if target_node:
                    if edge['Edge Type'] == 'MemberOf':
                        connections['member_of'].append(target_node)
                    elif edge['Edge Type'] == 'PerformerOf':
                        connections['performed'].append(target_node)
                    elif edge['Edge Type'] == 'ComposerOf':
                        connections['composed'].append(target_node)
                    elif edge['Edge Type'] == 'ProducerOf':
                        connections['produced'].append(target_node)
            elif edge['target'] == sailor_id:
                source_node = self.get_node_by_id(edge['source'])
                if source_node and edge['Edge Type'] == 'MemberOf':
                    connections['member_of'].append(source_node)
        
        for edge in self.edges:
            if edge['Edge Type'] in ['InStyleOf', 'DirectlySamples', 'CoverOf', 'InterpolatesFrom']:
                source_node = self.get_node_by_id(edge['source'])
                target_node = self.get_node_by_id(edge['target'])
                
                if source_node and target_node:
                    if any(song['id'] == edge['source'] for song in connections['performed']):
                        connections['influenced'].append(target_node)
                    elif any(song['id'] == edge['target'] for song in connections['performed']):
                        connections['influenced_by'].append(source_node)
        
        return connections
    
    def export_cleaned_data(self, output_prefix='cleaned'):
        cleaned_data = {
            'metadata': {
                'total_nodes': len(self.nodes),
                'total_edges': len(self.edges),
                'node_types': {k: len(v) for k, v in self.node_type_index.items()},
                'export_date': datetime.now().isoformat()
            },
            'nodes': list(self.nodes.values()),
            'edges': self.edges
        }
        
        with open(f'{output_prefix}_graph.json', 'w', encoding='utf-8') as f:
            json.dump(cleaned_data, f, indent=2, ensure_ascii=False)
        print(f"Cleaned graph data exported to {output_prefix}_graph.json")
        
        influence_by_year = self.get_influence_by_year()
        with open(f'{output_prefix}_influence_by_year.csv', 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['year', 'influence_count', 'details'])
            for year, influences in influence_by_year.items():
                writer.writerow([year, len(influences), str([i['source']['name'] for i in influences])])
        print(f"Influence by year exported to {output_prefix}_influence_by_year.csv")
        
        genre_connections = self.get_genre_influence_network()
        with open(f'{output_prefix}_genre_connections.csv', 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['source_genre', 'target_genre', 'count'])
            for source, targets in genre_connections.items():
                for target, count in targets.items():
                    writer.writerow([source, target, count])
        print(f"Genre connections exported to {output_prefix}_genre_connections.csv")
        
        artist_influence = self.get_artist_influence()
        with open(f'{output_prefix}_artist_influence.csv', 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['artist', 'influenced_by_oceanus', 'influenced_oceanus'])
            for artist, stats in artist_influence.items():
                writer.writerow([artist, stats['influenced_by_oceanus'], stats['influenced_oceanus']])
        print(f"Artist influence exported to {output_prefix}_artist_influence.csv")

def main():
    processor = GraphDataProcessor('MC1_graph.json')
    processor.load_data()
    
    print("\n=== Oceanus Folk Analysis ===")
    oceanus_songs, influence_edges = processor.analyze_oceanus_folk_influence()
    
    print("\n=== Influence by Year ===")
    influence_by_year = processor.get_influence_by_year()
    for year, influences in sorted(influence_by_year.items()):
        print(f"{year}: {len(influences)} influences")
    
    print("\n=== Top Genres Influenced by Oceanus Folk ===")
    genre_connections = processor.get_genre_influence_network()
    top_genres = sorted(genre_connections.items(), key=lambda x: x[1].get('incoming_from_oceanus', 0), reverse=True)[:10]
    for genre, stats in top_genres:
        print(f"{genre}: {stats.get('incoming_from_oceanus', 0)} incoming influences")
    
    print("\n=== Top Artists Influenced by Oceanus Folk ===")
    artist_influence = processor.get_artist_influence()
    top_artists = list(artist_influence.items())[:10]
    for artist, stats in top_artists:
        print(f"{artist}: {stats['influenced_by_oceanus']} influences from Oceanus Folk")
    
    print("\n=== Sailor Shift Connections ===")
    sailor_connections = processor.get_sailor_shift_connections()
    if sailor_connections:
        print(f"Member of: {[g['name'] for g in sailor_connections['member_of']]}")
        print(f"Performed {len(sailor_connections['performed'])} songs")
        print(f"Composed {len(sailor_connections['composed'])} songs")
        print(f"Produced {len(sailor_connections['produced'])} works")
    
    print("\n=== Exporting Cleaned Data ===")
    processor.export_cleaned_data()
    
    print("\n=== Analysis Complete ===")

if __name__ == '__main__':
    main()