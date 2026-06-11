import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

# Academic color palette (colorblind-friendly)
COLORS = {
    'primary': '#0173B2',      # Blue
    'secondary': '#DE8F05',    # Orange
    'tertiary': '#029E73',     # Green
    'quaternary': '#CC78BC',   # Purple
    'accent': '#ECE133',       # Yellow
    'dark_blue': '#56B4E9',    # Sky Blue
    'vermillion': '#D55E00',   # Red-Orange
    'reddish': '#CA9161',      # Reddish
    'background': '#FFFFFF',
    'text': '#333333'
}


def get_color_scale(base_color, n_colors, min_opacity=0.25):
    """
    Generate a color scale from light to dark based on a base color.
    Values will range from light (low) to deep (high).
    
    Args:
        base_color: Base hex color (e.g., '#0173B2')
        n_colors: Number of color steps in the scale
        min_opacity: Minimum opacity for the lightest color (0-1)
    
    Returns:
        List of [normalized_value, color] pairs for Plotly colorscale
    """
    import colorsys
    
    # Parse base color
    if base_color.startswith('#'):
        r = int(base_color[1:3], 16) / 255
        g = int(base_color[3:5], 16) / 255
        b = int(base_color[5:7], 16) / 255
    else:
        return [[0, base_color], [1, base_color]]
    
    # Convert to HLS to adjust lightness
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    
    # Generate colors from light to dark
    colorscale = []
    for i in range(n_colors):
        t = i / (n_colors - 1) if n_colors > 1 else 0
        # Lightness varies from light (0.4 + 0.5) to dark (0.2)
        new_l = 0.9 - t * 0.7  # 0.9 (very light) to 0.2 (dark)
        new_l = max(0.15, min(0.95, new_l))  # Clamp to valid range
        new_r, new_g, new_b = colorsys.hls_to_rgb(h, new_l, s)
        color = f'#{int(new_r*255):02x}{int(new_g*255):02x}{int(new_b*255):02x}'
        colorscale.append([t, color])
    
    return colorscale


def normalize_values(values):
    """Normalize values to 0-1 range for color mapping."""
    min_val = min(values)
    max_val = max(values)
    if max_val == min_val:
        return [0.5] * len(values)
    return [(v - min_val) / (max_val - min_val) for v in values]


def load_genre_data(filepath):
    """Load genre connections data from CSV file."""
    df = pd.read_csv(filepath)
    return df


def load_artist_data(filepath):
    """Load artist influence data from CSV file."""
    df = pd.read_csv(filepath)
    return df


def get_genres_influenced_by_oceanus(df):
    """Extract genres that have been influenced by Oceanus Folk."""
    influenced = df[df['target_genre'] == 'incoming_from_oceanus'].copy()
    influenced = influenced[['source_genre', 'count']].rename(columns={'count': 'influence_count'})
    influenced = influenced.sort_values('influence_count', ascending=False)
    return influenced


def get_genres_influencing_oceanus(df):
    """Extract genres that have influenced Oceanus Folk."""
    influencing = df[df['target_genre'] == 'outgoing_to'].copy()
    influencing = influencing[['source_genre', 'count']].rename(columns={'count': 'influence_count'})
    influencing = influencing.sort_values('influence_count', ascending=False)
    return influencing


def get_top_artists_influenced(df, top_n=15):
    """Get top artists influenced by Oceanus Folk."""
    top = df[df['influenced_by_oceanus'] > 0].nlargest(top_n, 'influenced_by_oceanus')
    return top[['artist', 'influenced_by_oceanus']].sort_values('influenced_by_oceanus', ascending=True)


def get_top_artists_influencing(df, top_n=15):
    """Get top artists who have influenced Oceanus Folk."""
    top = df[df['influenced_oceanus'] > 0].nlargest(top_n, 'influenced_oceanus')
    return top[['artist', 'influenced_oceanus']].sort_values('influenced_oceanus', ascending=True)


def create_genre_bar_chart(genres_df, title, color, orientation='h'):
    """Create a horizontal bar chart for genre influence data."""
    fig = go.Figure()
    
    # Generate color scale based on values
    n_colors = len(genres_df)
    colorscale = get_color_scale(color, n_colors)
    
    fig.add_trace(go.Bar(
        y=genres_df['source_genre'],
        x=genres_df['influence_count'],
        orientation=orientation,
        marker=dict(
            color=genres_df['influence_count'],
            colorscale=colorscale,
            line=dict(color='white', width=1)
        ),
        text=genres_df['influence_count'],
        textposition='outside',
        textfont=dict(size=10, family='Times New Roman'),
        hovertemplate='<b>%{y}</b><br>Influence Count: %{x}<extra></extra>'
    ))
    
    fig.update_layout(
        title={
            'text': title,
            'font': {'size': 14, 'weight': 'bold', 'family': 'Times New Roman'},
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
        margin={'l': 150, 'r': 50, 't': 60, 'b': 60},
        height=400,
        showlegend=False
    )
    
    return fig


def create_artist_bar_chart(artists_df, title, color, orientation='h'):
    """Create a horizontal bar chart for artist influence data."""
    fig = go.Figure()
    
    # Generate color scale based on values
    n_colors = len(artists_df)
    colorscale = get_color_scale(color, n_colors)
    
    fig.add_trace(go.Bar(
        y=artists_df['artist'],
        x=artists_df.iloc[:, 1],
        orientation=orientation,
        marker=dict(
            color=artists_df.iloc[:, 1],
            colorscale=colorscale,
            line=dict(color='white', width=1)
        ),
        text=artists_df.iloc[:, 1],
        textposition='outside',
        textfont=dict(size=10, family='Times New Roman'),
        hovertemplate='<b>%{y}</b><br>Influence Count: %{x}<extra></extra>'
    ))
    
    fig.update_layout(
        title={
            'text': title,
            'font': {'size': 14, 'weight': 'bold', 'family': 'Times New Roman'},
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
        margin={'l': 150, 'r': 50, 't': 60, 'b': 60},
        height=400,
        showlegend=False
    )
    
    return fig


def create_combined_visualization(genre_df, artist_df, output_file='task2-2_oceanus_influence.html'):
    """Create a comprehensive visualization with multiple subplots."""
    
    # Prepare data
    genres_influenced = get_genres_influenced_by_oceanus(genre_df).head(12)
    genres_influencing = get_genres_influencing_oceanus(genre_df).head(12)
    artists_influenced = get_top_artists_influenced(artist_df, 12)
    artists_influencing = get_top_artists_influencing(artist_df, 12)
    
    # Create color scales for each chart (light to dark based on values)
    blue_colorscale = get_color_scale('#0173B2', len(genres_influenced))
    orange_colorscale = get_color_scale('#DE8F05', len(genres_influencing))
    green_colorscale = get_color_scale('#029E73', len(artists_influenced))
    purple_colorscale = get_color_scale('#CC78BC', len(artists_influencing))
    
    # Create subplot figure
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=(
            '<b>Genres Influenced by Oceanus Folk</b>',
            '<b>Genres Influencing Oceanus Folk</b>',
            '<b>Top Artists Influenced by Oceanus Folk</b>',
            '<b>Top Artists Influencing Oceanus Folk</b>'
        ),
        horizontal_spacing=0.25,
        vertical_spacing=0.15
    )
    
    # 1. Genres influenced by Oceanus Folk (top-left)
    fig.add_trace(go.Bar(
        y=genres_influenced['source_genre'],
        x=genres_influenced['influence_count'],
        orientation='h',
        marker=dict(
            color=genres_influenced['influence_count'],
            colorscale=blue_colorscale,
            line=dict(color='white', width=1)
        ),
        text=genres_influenced['influence_count'],
        textposition='outside',
        textfont=dict(size=9, family='Times New Roman'),
        hovertemplate='<b>%{y}</b><br>Influenced Works: %{x}<extra></extra>',
        name='Influenced Genres'
    ), row=1, col=1)
    
    # 2. Genres influencing Oceanus Folk (top-right)
    fig.add_trace(go.Bar(
        y=genres_influencing['source_genre'],
        x=genres_influencing['influence_count'],
        orientation='h',
        marker=dict(
            color=genres_influencing['influence_count'],
            colorscale=orange_colorscale,
            line=dict(color='white', width=1)
        ),
        text=genres_influencing['influence_count'],
        textposition='outside',
        textfont=dict(size=9, family='Times New Roman'),
        hovertemplate='<b>%{y}</b><br>Influence Works: %{x}<extra></extra>',
        name='Influencing Genres'
    ), row=1, col=2)
    
    # 3. Artists influenced by Oceanus Folk (bottom-left)
    fig.add_trace(go.Bar(
        y=artists_influenced['artist'],
        x=artists_influenced['influenced_by_oceanus'],
        orientation='h',
        marker=dict(
            color=artists_influenced['influenced_by_oceanus'],
            colorscale=green_colorscale,
            line=dict(color='white', width=1)
        ),
        text=artists_influenced['influenced_by_oceanus'],
        textposition='outside',
        textfont=dict(size=9, family='Times New Roman'),
        hovertemplate='<b>%{y}</b><br>Influenced Works: %{x}<extra></extra>',
        name='Influenced Artists'
    ), row=2, col=1)
    
    # 4. Artists influencing Oceanus Folk (bottom-right)
    fig.add_trace(go.Bar(
        y=artists_influencing['artist'],
        x=artists_influencing['influenced_oceanus'],
        orientation='h',
        marker=dict(
            color=artists_influencing['influenced_oceanus'],
            colorscale=purple_colorscale,
            line=dict(color='white', width=1)
        ),
        text=artists_influencing['influenced_oceanus'],
        textposition='outside',
        textfont=dict(size=9, family='Times New Roman'),
        hovertemplate='<b>%{y}</b><br>Influence Works: %{x}<extra></extra>',
        name='Influencing Artists'
    ), row=2, col=2)
    
    # Update axes
    for i in [1, 2]:
        for j in [1, 2]:
            fig.update_xaxes(
                title_text='Influence Count',
                title_font=dict(size=11, family='Times New Roman'),
                tickfont=dict(size=9, family='Times New Roman'),
                showgrid=True,
                gridcolor='#E5E5E5',
                gridwidth=0.5,
                row=i, col=j
            )
            fig.update_yaxes(
                tickfont=dict(size=9, family='Times New Roman'),
                showgrid=False,
                row=i, col=j
            )
    
    # Update layout
    fig.update_layout(
        title={
            'text': 'Oceanus Folk Influence Analysis: Genres and Artists',
            'font': {'size': 18, 'weight': 'bold', 'family': 'Times New Roman'},
            'x': 0.5,
            'y': 0.98
        },
        paper_bgcolor='white',
        plot_bgcolor='white',
        margin={'l': 120, 'r': 80, 't': 100, 'b': 60},
        height=900,
        width=1200,
        showlegend=False,
        hovermode='closest'
    )
    
    # Update subplot title fonts
    for annotation in fig['layout']['annotations']:
        annotation['font'] = dict(size=13, family='Times New Roman')
    
    # Create output folder
    output_folder = 'output'
    os.makedirs(output_folder, exist_ok=True)
    
    # Build path
    html_path = os.path.join(output_folder, output_file)
    
    # Save HTML
    fig.write_html(html_path, include_plotlyjs='cdn')
    print(f"Interactive HTML saved to: {html_path}")
    
    return fig


def create_sunburst_visualization(genre_df, artist_df, output_file='task2-2_sunburst.html'):
    """Create sunburst charts for influence analysis."""
    
    # Prepare data for genres influenced by Oceanus
    genres_influenced = get_genres_influenced_by_oceanus(genre_df).head(15)
    genres_influencing = get_genres_influencing_oceanus(genre_df).head(15)
    
    # Create subplot for two sunbursts
    fig = make_subplots(
        rows=1, cols=2,
        specs=[[{'type': 'sunburst'}, {'type': 'sunburst'}]],
        subplot_titles=(
            '<b>Genres Influenced by Oceanus Folk</b>',
            '<b>Genres Influencing Oceanus Folk</b>'
        )
    )
    
    # Sunburst 1: Genres influenced by Oceanus
    labels_1 = ['Oceanus Folk'] + list(genres_influenced['source_genre'])
    parents_1 = [''] + ['Oceanus Folk'] * len(genres_influenced)
    values_1 = [genres_influenced['influence_count'].sum()] + list(genres_influenced['influence_count'])
    
    fig.add_trace(go.Sunburst(
        labels=labels_1,
        parents=parents_1,
        values=values_1,
        branchvalues='total',
        marker=dict(
            colors=['#0173B2'] + [COLORS['primary']] * len(genres_influenced),
            line=dict(color='white', width=1)
        ),
        hovertemplate='<b>%{label}</b><br>Influence Count: %{value}<extra></extra>',
        textfont=dict(size=10, family='Times New Roman')
    ), row=1, col=1)
    
    # Sunburst 2: Genres influencing Oceanus
    labels_2 = ['Oceanus Folk'] + list(genres_influencing['source_genre'])
    parents_2 = [''] + ['Oceanus Folk'] * len(genres_influencing)
    values_2 = [genres_influencing['influence_count'].sum()] + list(genres_influencing['influence_count'])
    
    fig.add_trace(go.Sunburst(
        labels=labels_2,
        parents=parents_2,
        values=values_2,
        branchvalues='total',
        marker=dict(
            colors=['#DE8F05'] + [COLORS['secondary']] * len(genres_influencing),
            line=dict(color='white', width=1)
        ),
        hovertemplate='<b>%{label}</b><br>Influence Count: %{value}<extra></extra>',
        textfont=dict(size=10, family='Times New Roman')
    ), row=1, col=2)
    
    # Update layout
    fig.update_layout(
        title={
            'text': 'Oceanus Folk Genre Influence Distribution',
            'font': {'size': 18, 'weight': 'bold', 'family': 'Times New Roman'},
            'x': 0.5,
            'y': 0.95
        },
        paper_bgcolor='white',
        margin={'l': 50, 'r': 50, 't': 80, 'b': 50},
        height=600,
        width=1200
    )
    
    # Update subplot title fonts
    for annotation in fig['layout']['annotations']:
        annotation['font'] = dict(size=14, family='Times New Roman')
    
    # Save
    output_folder = 'output'
    os.makedirs(output_folder, exist_ok=True)
    html_path = os.path.join(output_folder, output_file)
    fig.write_html(html_path, include_plotlyjs='cdn')
    print(f"Sunburst HTML saved to: {html_path}")
    
    return fig


def create_network_style_visualization(genre_df, output_file='task2-2_network.html'):
    """Create a network-style visualization showing bidirectional influence."""
    
    # Get top genres for both directions
    genres_influenced = get_genres_influenced_by_oceanus(genre_df).head(10)
    genres_influencing = get_genres_influencing_oceanus(genre_df).head(10)
    
    fig = go.Figure()
    
    # Add Oceanus Folk as central node
    fig.add_trace(go.Scatter(
        x=[0], y=[0],
        mode='markers+text',
        marker=dict(size=60, color='#0173B2', line=dict(color='white', width=3)),
        text=['Oceanus Folk'],
        textposition='top center',
        textfont=dict(size=14, weight='bold', family='Times New Roman'),
        hoverinfo='text',
        name='Oceanus Folk'
    ))
    
    # Add influenced genres (left side)
    for i, (_, row) in enumerate(genres_influenced.iterrows()):
        angle = 180 - (i / len(genres_influenced)) * 160 - 10
        x = 3 * (1 - abs(angle - 180) / 90) * (1 if angle < 180 else -1)
        y = (i - len(genres_influenced)/2) * 0.5
        
        fig.add_trace(go.Scatter(
            x=[x], y=[y],
            mode='markers+text',
            marker=dict(
                size=20 + row['influence_count'] * 0.5,
                color=COLORS['primary'],
                line=dict(color='white', width=2)
            ),
            text=[row['source_genre']],
            textposition='middle right',
            textfont=dict(size=10, family='Times New Roman'),
            hovertemplate=f"<b>{row['source_genre']}</b><br>Influenced by Oceanus: {row['influence_count']}<extra></extra>",
            showlegend=False
        ))
        
        # Add connecting line
        fig.add_trace(go.Scatter(
            x=[0, x], y=[0, y],
            mode='lines',
            line=dict(color=COLORS['primary'], width=row['influence_count'] * 0.1),
            hoverinfo='skip',
            showlegend=False
        ))
    
    # Add influencing genres (right side)
    for i, (_, row) in enumerate(genres_influencing.iterrows()):
        x = 6
        y = (i - len(genres_influencing)/2) * 0.5
        
        fig.add_trace(go.Scatter(
            x=[x], y=[y],
            mode='markers+text',
            marker=dict(
                size=20 + row['influence_count'] * 0.5,
                color=COLORS['secondary'],
                line=dict(color='white', width=2)
            ),
            text=[row['source_genre']],
            textposition='middle left',
            textfont=dict(size=10, family='Times New Roman'),
            hovertemplate=f"<b>{row['source_genre']}</b><br>Influenced Oceanus: {row['influence_count']}<extra></extra>",
            showlegend=False
        ))
        
        # Add connecting line
        fig.add_trace(go.Scatter(
            x=[0, x], y=[0, y],
            mode='lines',
            line=dict(color=COLORS['secondary'], width=row['influence_count'] * 0.1, dash='dot'),
            hoverinfo='skip',
            showlegend=False
        ))
    
    # Add legend annotations
    fig.add_annotation(
        x=-3, y=5,
        text='<b>Influenced by Oceanus Folk</b>',
        font=dict(size=12, color=COLORS['primary'], family='Times New Roman'),
        showarrow=False
    )
    fig.add_annotation(
        x=6, y=5,
        text='<b>Influencing Oceanus Folk</b>',
        font=dict(size=12, color=COLORS['secondary'], family='Times New Roman'),
        showarrow=False
    )
    
    fig.update_layout(
        title={
            'text': 'Oceanus Folk: Bidirectional Genre Influence Network',
            'font': {'size': 18, 'weight': 'bold', 'family': 'Times New Roman'},
            'x': 0.5
        },
        xaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
        yaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
        paper_bgcolor='white',
        plot_bgcolor='white',
        margin={'l': 50, 'r': 50, 't': 80, 'b': 50},
        height=700,
        width=1200,
        showlegend=False
    )
    
    # Save
    output_folder = 'output'
    os.makedirs(output_folder, exist_ok=True)
    html_path = os.path.join(output_folder, output_file)
    fig.write_html(html_path, include_plotlyjs='cdn')
    print(f"Network HTML saved to: {html_path}")
    
    return fig


def print_statistics(genre_df, artist_df):
    """Print key statistics about the influence data."""
    print("\n" + "="*70)
    print("Oceanus Folk Genre and Artist Influence Statistics")
    print("="*70)
    
    # Genre statistics
    genres_influenced = get_genres_influenced_by_oceanus(genre_df)
    genres_influencing = get_genres_influencing_oceanus(genre_df)
    
    print("\n--- Genre Influence Analysis ---")
    print(f"\nGenres influenced by Oceanus Folk: {len(genres_influenced)}")
    print(f"Total influence events (outgoing): {genres_influenced['influence_count'].sum()}")
    print(f"\nTop 5 genres influenced by Oceanus Folk:")
    for i, row in genres_influenced.head(5).iterrows():
        print(f"  {row['source_genre']}: {row['influence_count']} works")
    
    print(f"\nGenres influencing Oceanus Folk: {len(genres_influencing)}")
    print(f"Total influence events (incoming): {genres_influencing['influence_count'].sum()}")
    print(f"\nTop 5 genres influencing Oceanus Folk:")
    for i, row in genres_influencing.head(5).iterrows():
        print(f"  {row['source_genre']}: {row['influence_count']} works")
    
    # Artist statistics
    artists_influenced = artist_df[artist_df['influenced_by_oceanus'] > 0]
    artists_influencing = artist_df[artist_df['influenced_oceanus'] > 0]
    
    print("\n--- Artist Influence Analysis ---")
    print(f"\nArtists influenced by Oceanus Folk: {len(artists_influenced)}")
    print(f"Total artist influence events (outgoing): {artists_influenced['influenced_by_oceanus'].sum()}")
    print(f"\nTop 5 artists influenced by Oceanus Folk:")
    top_artists = artists_influenced.nlargest(5, 'influenced_by_oceanus')
    for _, row in top_artists.iterrows():
        print(f"  {row['artist']}: {row['influenced_by_oceanus']} works")
    
    print(f"\nArtists influencing Oceanus Folk: {len(artists_influencing)}")
    print(f"Total artist influence events (incoming): {artists_influencing['influenced_oceanus'].sum()}")
    print(f"\nTop 5 artists influencing Oceanus Folk:")
    top_influencers = artists_influencing.nlargest(5, 'influenced_oceanus')
    for _, row in top_influencers.iterrows():
        print(f"  {row['artist']}: {row['influenced_oceanus']} works")


def main():
    # Load data
    genre_df = load_genre_data('cleaned_genre_connections.csv')
    artist_df = load_artist_data('cleaned_artist_influence.csv')
    
    # Print statistics
    print_statistics(genre_df, artist_df)
    
    # Create combined bar chart visualization
    print("\n" + "="*70)
    print("Creating Visualizations...")
    print("="*70)
    
    create_combined_visualization(genre_df, artist_df, 'task2-2_oceanus_influence.html')
    create_sunburst_visualization(genre_df, artist_df, 'task2-2_sunburst.html')
    create_network_style_visualization(genre_df, 'task2-2_network.html')
    
    print("\n" + "="*70)
    print("All Visualizations Complete!")
    print("="*70)
    print("\nGenerated files:")
    print("  - output/task2-2_oceanus_influence.html (Main bar chart visualization)")
    print("  - output/task2-2_sunburst.html (Sunburst chart visualization)")
    print("  - output/task2-2_network.html (Network-style visualization)")


if __name__ == '__main__':
    main()
