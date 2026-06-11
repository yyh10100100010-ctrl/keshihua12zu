"""
Task 2-3: How has Oceanus Folk changed with the rise of Sailor Shift?
From which genres does it draw most of its contemporary inspiration?
"""

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
import os

# Color palette (colorblind-friendly academic colors)
COLORS = {
    'primary': '#0173B2',      # Blue
    'secondary': '#DE8F05',    # Orange  
    'tertiary': '#029E73',     # Green
    'quaternary': '#CC78BC',   # Purple
    'accent': '#ECE133',       # Yellow
    'dark_blue': '#56B4E9',    # Sky Blue
    'vermillion': '#D55E00',   # Red-Orange
    'background': '#FFFFFF',
    'text': '#333333'
}


def get_color_scale(base_color, n_colors):
    """Generate a color scale from light to dark based on a base color."""
    import colorsys
    
    if base_color.startswith('#'):
        r = int(base_color[1:3], 16) / 255
        g = int(base_color[3:5], 16) / 255
        b = int(base_color[5:7], 16) / 255
    else:
        return [[0, base_color], [1, base_color]]
    
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    
    colorscale = []
    for i in range(n_colors):
        t = i / (n_colors - 1) if n_colors > 1 else 0
        new_l = 0.85 - t * 0.65
        new_l = max(0.15, min(0.95, new_l))
        new_r, new_g, new_b = colorsys.hls_to_rgb(h, new_l, s)
        color = f'#{int(new_r*255):02x}{int(new_g*255):02x}{int(new_b*255):02x}'
        colorscale.append([t, color])
    
    return colorscale


def load_data():
    """Load all necessary data files."""
    graph_path = 'cleaned_graph.json'
    artist_path = 'cleaned_artist_influence.csv'
    genre_path = 'cleaned_genre_connections.csv'
    
    with open(graph_path, 'r', encoding='utf-8') as f:
        graph = json.load(f)
    
    artist_df = pd.read_csv(artist_path)
    genre_df = pd.read_csv(genre_path)
    
    return graph, artist_df, genre_df


def get_genres_influencing_oceanus(genre_df):
    """Extract genres that have influenced Oceanus Folk (outgoing_to)."""
    influencing = genre_df[genre_df['target_genre'] == 'outgoing_to'].copy()
    influencing = influencing[['source_genre', 'count']].rename(columns={'count': 'influence_count'})
    influencing = influencing.sort_values('influence_count', ascending=False)
    return influencing


def get_artists_influencing_oceanus(artist_df, top_n=20):
    """Get top artists who have influenced Oceanus Folk."""
    top = artist_df[artist_df['influenced_oceanus'] > 0].nlargest(top_n, 'influenced_oceanus')
    return top[['artist', 'influenced_oceanus']].sort_values('influenced_oceanus', ascending=True)


def get_oceanus_folk_songs_by_era(graph):
    """Analyze Oceanus Folk songs by era to understand how the genre evolved."""
    songs = []
    for node in graph['nodes']:
        if node.get('Node Type') == 'Song' and node.get('genre') == 'Oceanus Folk':
            year = node.get('release_date', node.get('written_date', 'Unknown'))
            if year != 'Unknown' and str(year).isdigit():
                year = int(year)
                songs.append({
                    'name': node.get('name', 'Unknown'),
                    'year': year,
                    'era': categorize_era(year)
                })
    return pd.DataFrame(songs)


def categorize_era(year):
    """Categorize year into musical era."""
    if year < 2020:
        return 'Pre-Breakthrough (Before 2028)'
    elif year < 2028:
        return 'Ivy Echoes Era (2020-2027)'
    elif year < 2035:
        return 'Global Rise (2028-2034)'
    else:
        return 'Contemporary (2035+)'


def create_genre_inspiration_sunburst(genre_df, output_path):
    """Create a sunburst chart showing genre inspiration hierarchy."""
    
    # Get genres influencing Oceanus Folk
    influencing = genre_df[genre_df['target_genre'] == 'outgoing_to'].copy()
    
    # Build hierarchical data for sunburst
    labels = ['Oceanus Folk']
    parents = ['']
    values = [influencing['count'].sum()]
    
    for _, row in influencing.iterrows():
        labels.append(row['source_genre'])
        parents.append('Oceanus Folk')
        values.append(row['count'])
    
    # Filter to genres with significant influence
    fig = go.Figure(go.Sunburst(
        labels=labels,
        parents=parents,
        values=values,
        branchvalues='total',
        maxdepth=2,
        hovertemplate='<b>%{label}</b><br>Influence Count: %{value}<extra></extra>',
        marker=dict(
            colors=[COLORS['tertiary']] + get_color_scale(COLORS['secondary'], len(influencing)),
            line=dict(color='white', width=1.5)
        ),
        textfont=dict(family='Times New Roman', size=12)
    ))
    
    fig.update_layout(
        title={
            'text': '<b>Genres Influencing Oceanus Folk</b><br><sup>Contemporary Inspirations of Oceanus Folk</sup>',
            'font': {'size': 18, 'weight': 'bold', 'family': 'Times New Roman'},
            'x': 0.5
        },
        margin=dict(t=80, l=20, r=20, b=20),
        paper_bgcolor='white'
    )
    
    fig.write_html(output_path)
    print(f"Sunburst chart saved to {output_path}")
    return fig


def create_genre_bar_chart(genre_df, output_path):
    """Create horizontal bar chart showing genres influencing Oceanus Folk."""
    
    influencing = get_genres_influencing_oceanus(genre_df).head(15)
    
    colorscale = get_color_scale(COLORS['secondary'], len(influencing))
    
    fig = go.Figure(go.Bar(
        y=influencing['source_genre'],
        x=influencing['influence_count'],
        orientation='h',
        marker=dict(
            color=influencing['influence_count'],
            colorscale=colorscale,
            line=dict(color='white', width=1)
        ),
        text=influencing['influence_count'],
        textposition='outside',
        textfont=dict(size=11, family='Times New Roman'),
        hovertemplate='<b>%{y}</b><br>Influence Count: %{x}<extra></extra>'
    ))
    
    fig.update_layout(
        title={
            'text': '<b>Genres Influencing Oceanus Folk</b><br><sup>Sources of Contemporary Inspiration</sup>',
            'font': {'size': 16, 'weight': 'bold', 'family': 'Times New Roman'},
            'x': 0.5
        },
        xaxis={
            'title': 'Influence Count',
            'title_font': {'size': 12, 'family': 'Times New Roman'},
            'tickfont': {'size': 10, 'family': 'Times New Roman'},
            'showgrid': True,
            'gridcolor': '#E5E5E5',
            'gridwidth': 0.5
        },
        yaxis={
            'title': '',
            'tickfont': {'size': 10, 'family': 'Times New Roman'},
            'showgrid': False
        },
        paper_bgcolor='white',
        plot_bgcolor='white',
        margin={'l': 150, 'r': 80, 't': 80, 'b': 60},
        height=500,
        showlegend=False
    )
    
    fig.write_html(output_path)
    print(f"Genre bar chart saved to {output_path}")
    return fig


def create_artist_influence_chart(artist_df, output_path):
    """Create chart showing top artists influencing Oceanus Folk."""
    
    artists = get_artists_influencing_oceanus(artist_df, 15)
    
    colorscale = get_color_scale(COLORS['quaternary'], len(artists))
    
    fig = go.Figure(go.Bar(
        y=artists['artist'],
        x=artists['influenced_oceanus'],
        orientation='h',
        marker=dict(
            color=artists['influenced_oceanus'],
            colorscale=colorscale,
            line=dict(color='white', width=1)
        ),
        text=artists['influenced_oceanus'],
        textposition='outside',
        textfont=dict(size=10, family='Times New Roman'),
        hovertemplate='<b>%{y}</b><br>Influence Score: %{x}<extra></extra>'
    ))
    
    fig.update_layout(
        title={
            'text': '<b>Artists Influencing Oceanus Folk</b><br><sup>Key Contributors to Contemporary Oceanus Folk</sup>',
            'font': {'size': 16, 'weight': 'bold', 'family': 'Times New Roman'},
            'x': 0.5
        },
        xaxis={
            'title': 'Influence Score',
            'title_font': {'size': 12, 'family': 'Times New Roman'},
            'tickfont': {'size': 10, 'family': 'Times New Roman'},
            'showgrid': True,
            'gridcolor': '#E5E5E5',
            'gridwidth': 0.5
        },
        yaxis={
            'title': '',
            'tickfont': {'size': 10, 'family': 'Times New Roman'},
            'showgrid': False
        },
        paper_bgcolor='white',
        plot_bgcolor='white',
        margin={'l': 150, 'r': 80, 't': 80, 'b': 60},
        height=500,
        showlegend=False
    )
    
    fig.write_html(output_path)
    print(f"Artist influence chart saved to {output_path}")
    return fig


def create_era_evolution_chart(graph, output_path):
    """Create visualization showing how Oceanus Folk evolved across eras."""
    
    songs_df = get_oceanus_folk_songs_by_era(graph)
    
    if songs_df.empty:
        print("No Oceanus Folk songs found with valid years")
        return None
    
    era_counts = songs_df['era'].value_counts().reset_index()
    era_counts.columns = ['Era', 'Count']
    
    # Order by chronological order
    era_order = [
        'Pre-Breakthrough (Before 2028)',
        'Ivy Echoes Era (2020-2027)', 
        'Global Rise (2028-2034)',
        'Contemporary (2035+)'
    ]
    era_counts['Era'] = pd.Categorical(era_counts['Era'], categories=era_order, ordered=True)
    era_counts = era_counts.sort_values('Era')
    
    colors = [COLORS['dark_blue'], COLORS['primary'], COLORS['tertiary'], COLORS['vermillion']]
    
    fig = go.Figure()
    
    for i, (idx, row) in enumerate(era_counts.iterrows()):
        fig.add_trace(go.Bar(
            x=[row['Era']],
            y=[row['Count']],
            marker_color=colors[i % len(colors)],
            text=row['Count'],
            textposition='outside',
            textfont=dict(size=14, family='Times New Roman'),
            hovertemplate=f"<b>{row['Era']}</b><br>Number of Songs: {row['Count']}<extra></extra>"
        ))
    
    fig.update_layout(
        title={
            'text': '<b>Evolution of Oceanus Folk Songs by Era</b><br><sup>How the Genre Grew with Sailor Shift\'s Rise</sup>',
            'font': {'size': 16, 'weight': 'bold', 'family': 'Times New Roman'},
            'x': 0.5
        },
        xaxis={
            'title': '',
            'tickfont': {'size': 10, 'family': 'Times New Roman', 'color': COLORS['text']},
            'showgrid': False
        },
        yaxis={
            'title': 'Number of Songs',
            'title_font': {'size': 12, 'family': 'Times New Roman'},
            'tickfont': {'size': 10, 'family': 'Times New Roman'},
            'showgrid': True,
            'gridcolor': '#E5E5E5',
            'gridwidth': 0.5
        },
        paper_bgcolor='white',
        plot_bgcolor='white',
        margin={'l': 80, 'r': 50, 't': 80, 'b': 120},
        height=450,
        showlegend=False
    )
    
    fig.write_html(output_path)
    print(f"Era evolution chart saved to {output_path}")
    return fig


def create_comprehensive_dashboard(genre_df, artist_df, graph, output_path):
    """Create a comprehensive dashboard combining all visualizations."""
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            '<b>Genres Influencing Oceanus Folk</b>',
            '<b>Top Artists Influencing Oceanus Folk</b>',
            '<b>Oceanus Folk Evolution by Era</b>',
            '<b>Inspiration Flow to Oceanus Folk</b>'
        ),
        horizontal_spacing=0.18,
        vertical_spacing=0.18,
        specs=[
            [{"type": "bar"}, {"type": "bar"}],
            [{"type": "bar"}, {"type": "domain"}]
        ]
    )
    
    # 1. Top-left: Genre bar chart
    influencing = get_genres_influencing_oceanus(genre_df).head(10)
    colorscale_genre = get_color_scale(COLORS['secondary'], len(influencing))
    
    fig.add_trace(go.Bar(
        y=influencing['source_genre'],
        x=influencing['influence_count'],
        orientation='h',
        marker=dict(
            color=influencing['influence_count'],
            colorscale=colorscale_genre,
            line=dict(color='white', width=1)
        ),
        text=influencing['influence_count'],
        textposition='outside',
        textfont=dict(size=9, family='Times New Roman'),
        hovertemplate='<b>%{y}</b><br>Count: %{x}<extra></extra>'
    ), row=1, col=1)
    
    # 2. Top-right: Artist bar chart
    artists = get_artists_influencing_oceanus(artist_df, 10)
    colorscale_artist = get_color_scale(COLORS['quaternary'], len(artists))
    
    fig.add_trace(go.Bar(
        y=artists['artist'],
        x=artists['influenced_oceanus'],
        orientation='h',
        marker=dict(
            color=artists['influenced_oceanus'],
            colorscale=colorscale_artist,
            line=dict(color='white', width=1)
        ),
        text=artists['influenced_oceanus'],
        textposition='outside',
        textfont=dict(size=9, family='Times New Roman'),
        hovertemplate='<b>%{y}</b><br>Score: %{x}<extra></extra>'
    ), row=1, col=2)
    
    # 3. Bottom-left: Era evolution
    songs_df = get_oceanus_folk_songs_by_era(graph)
    if not songs_df.empty:
        era_counts = songs_df['era'].value_counts().reset_index()
        era_counts.columns = ['Era', 'Count']
        era_order = [
            'Pre-Breakthrough (Before 2028)',
            'Ivy Echoes Era (2020-2027)', 
            'Global Rise (2028-2034)',
            'Contemporary (2035+)'
        ]
        era_counts['Era'] = pd.Categorical(era_counts['Era'], categories=era_order, ordered=True)
        era_counts = era_counts.sort_values('Era')
        colors_era = [COLORS['dark_blue'], COLORS['primary'], COLORS['tertiary'], COLORS['vermillion']]
        
        fig.add_trace(go.Bar(
            x=era_counts['Era'],
            y=era_counts['Count'],
            marker_color=colors_era[:len(era_counts)],
            text=era_counts['Count'],
            textposition='outside',
            textfont=dict(size=10, family='Times New Roman'),
            hovertemplate='<b>%{x}</b><br>Count: %{y}<extra></extra>'
        ), row=2, col=1)
    
    # 4. Bottom-right: Sunburst for inspiration flow
    genres_inf = get_genres_influencing_oceanus(genre_df)
    
    labels = ['Oceanus Folk']
    parents = ['']
    values = [genres_inf['influence_count'].sum()]
    
    for _, row in genres_inf.head(12).iterrows():
        labels.append(row['source_genre'])
        parents.append('Oceanus Folk')
        values.append(row['influence_count'])
    
    fig.add_trace(go.Sunburst(
        labels=labels,
        parents=parents,
        values=values,
        branchvalues='total',
        maxdepth=2,
        marker=dict(
            colors=[COLORS['tertiary']] + get_color_scale(COLORS['secondary'], len(genres_inf.head(12))),
            line=dict(color='white', width=1)
        ),
        textfont=dict(family='Times New Roman', size=9)
    ), row=2, col=2)
    
    # Update layout
    fig.update_layout(
        title={
            'text': '<b>Task 2-3: How Oceanus Folk Has Evolved</b><br><sup>Contemporary Inspirations and Genre Transformation</sup>',
            'font': {'size': 18, 'weight': 'bold', 'family': 'Times New Roman'},
            'x': 0.5
        },
        paper_bgcolor='white',
        plot_bgcolor='white',
        height=900,
        showlegend=False
    )
    
    # Update axes
    fig.update_xaxes(title_text='Influence Count', row=1, col=1, showgrid=True, gridcolor='#E5E5E5')
    fig.update_xaxes(title_text='Influence Score', row=1, col=2, showgrid=True, gridcolor='#E5E5E5')
    fig.update_xaxes(title_text='', row=2, col=1, showgrid=False)
    fig.update_yaxes(title_text='Number of Songs', row=2, col=1, showgrid=True, gridcolor='#E5E5E5')
    
    fig.write_html(output_path)
    print(f"Comprehensive dashboard saved to {output_path}")
    return fig


def main():
    """Main function to generate all visualizations for Task 2-3."""
    
    output_dir = 'output'
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    print("Loading data...")
    graph, artist_df, genre_df = load_data()
    
    print("Generating visualizations...")
    
    # Generate individual charts
    create_genre_bar_chart(
        genre_df, 
        os.path.join(output_dir, 'task2-3_genre_inspiration.html')
    )
    
    create_artist_influence_chart(
        artist_df, 
        os.path.join(output_dir, 'task2-3_artist_influence.html')
    )
    
    create_genre_inspiration_sunburst(
        genre_df,
        os.path.join(output_dir, 'task2-3_sunburst.html')
    )
    
    create_era_evolution_chart(
        graph,
        os.path.join(output_dir, 'task2-3_era_evolution.html')
    )
    
    # Generate comprehensive dashboard
    create_comprehensive_dashboard(
        genre_df, artist_df, graph,
        os.path.join(output_dir, 'task2-3_oceanus_evolution.html')
    )
    
    print("\nAll visualizations generated successfully!")


if __name__ == '__main__':
    main()