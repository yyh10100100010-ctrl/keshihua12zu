import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os

# Academic color palette (colorblind-friendly)
COLORS = {
    'primary': '#0173B2',      # Blue
    'secondary': '#DE8F05',    # Orange
    'tertiary': '#029E73',     # Green
    'quaternary': '#CC78BC',   # Purple
    'background': '#FFFFFF',
    'text': '#333333'
}

def load_influence_data(filepath):
    """Load influence by year data from CSV file."""
    df = pd.read_csv(filepath)
    df['year'] = df['year'].astype(int)
    df['influence_count'] = df['influence_count'].astype(int)
    return df

def parse_details(details_str):
    """Parse the details string into a list of song names."""
    try:
        cleaned = details_str.strip().strip('[]')
        songs = []
        current = ''
        in_quotes = False
        
        for char in cleaned:
            if char == '"' or char == "'":
                in_quotes = not in_quotes
            elif char == ',' and not in_quotes:
                if current.strip():
                    songs.append(current.strip().strip("'\""))
                current = ''
            else:
                current += char
        
        if current.strip():
            songs.append(current.strip().strip("'\""))
        
        return list(dict.fromkeys(songs))
    except:
        return [details_str]

def plot_time_series_plotly(df, output_file='task2-1_influence_timeline.html'):
    """
    Create interactive time series visualization using Plotly.
    Outputs interactive HTML file with hover tooltips, zoom, pan, and other features.
    """
    # Calculate moving average
    df['moving_avg'] = df['influence_count'].rolling(window=3, center=True, min_periods=1).mean()
    
    # Create figure
    fig = go.Figure()
    
    # Add main line with markers
    df['hover_text'] = df.apply(lambda row: create_hover_text(row), axis=1)
    
    # MODIFIED: Hover styling (blue border, white bg, black text)
    fig.add_trace(go.Scatter(
        x=df['year'],
        y=df['influence_count'],
        name='Influence Count',
        mode='lines+markers',
        line=dict(color=COLORS['primary'], width=2),
        marker=dict(
            color=COLORS['primary'],
            size=8,
            line=dict(color='white', width=1.5)
        ),
        customdata=df['hover_text'],
        hovertemplate='%{customdata}<extra></extra>',
        hoverlabel=dict(
            bgcolor='white',
            bordercolor=COLORS['primary'],
            font=dict(color=COLORS['text']),
            font_size=12,
            align='left'
        ),
        showlegend=True
    ))
    
    # Add area fill
    fig.add_trace(go.Scatter(
        x=df['year'],
        y=df['influence_count'],
        name='',
        mode='none',
        fill='tozeroy',
        fillcolor='rgba(1, 115, 178, 0.2)',
        showlegend=False
    ))
    
    # Add moving average
    fig.add_trace(go.Scatter(
        x=df['year'],
        y=df['moving_avg'],
        name='3-Year Moving Average',
        mode='lines',
        line=dict(color=COLORS['secondary'], width=2, dash='dash'),
        hovertemplate='Year: %{x}<br>Avg Influences: %{y:.1f}',
        showlegend=True
    ))
    
    # Add vertical line annotation for Sailor Shift's breakthrough
    fig.add_vline(
        x=2028,
        line_dash='dot',
        line_color=COLORS['tertiary'],
        line_width=2,
        annotation_text="Sailor Shift's Breakthrough",
        annotation_position='top',
        annotation_font=dict(size=10, color=COLORS['tertiary'])
    )
    
    # Add phase annotations as shapes
    fig.add_vrect(
        x0=2004, x1=2016,
        fillcolor='rgba(204, 120, 188, 0.15)',
        line_width=0
    )
    
    fig.add_vrect(
        x0=2017, x1=2022,
        fillcolor='rgba(2, 158, 115, 0.15)',
        line_width=0
    )
    
    # MODIFIED: Peak Phase ONLY marked up to 2030 (but data beyond 2030 remains visible)
    fig.add_vrect(
        x0=2023, x1=2030,
        fillcolor='rgba(1, 115, 178, 0.15)',
        line_width=0
    )
    
    # Add phase text annotations
    fig.add_annotation(
        x=2010, y=df['influence_count'].max() * 1.08,
        text='Early Phase',
        font=dict(size=11, color=COLORS['quaternary'], weight='bold'),
        showarrow=False
    )
    fig.add_annotation(
        x=2019.5, y=df['influence_count'].max() * 1.08,
        text='Growth Phase',
        font=dict(size=11, color=COLORS['tertiary'], weight='bold'),
        showarrow=False
    )
    fig.add_annotation(
        x=2026.5, y=df['influence_count'].max() * 1.08,  # Centered in 2023-2030
        text='Peak Phase',
        font=dict(size=11, color=COLORS['primary'], weight='bold'),
        showarrow=False
    )
    
    # MODIFIED: X-axis range dynamically adjusts to show ALL data (including beyond 2030)
    max_year = df['year'].max()
    x_range = [2003, max_year + 1]  # Ensures all data is visible
    
    # Update layout
    fig.update_layout(
        title={
            'text': 'Temporal Evolution of Oceanus Folk Influence in Music Industry',
            'font': {'size': 16, 'weight': 'bold', 'family': 'Times New Roman'},
            'x': 0.5,
            'y': 0.95
        },
        xaxis={
            'title': 'Year',
            'title_font': {'size': 14, 'weight': 'bold', 'family': 'Times New Roman'},
            'tickfont': {'size': 10, 'family': 'Times New Roman'},
            'tickangle': -45,
            'showgrid': True,
            'gridcolor': '#CCCCCC',
            'gridwidth': 0.5,
            'range': x_range  # Dynamically set to show all years
        },
        yaxis={
            'title': 'Number of Influences',
            'title_font': {'size': 14, 'weight': 'bold', 'family': 'Times New Roman'},
            'tickfont': {'size': 11, 'family': 'Times New Roman'},
            'showgrid': True,
            'gridcolor': '#CCCCCC',
            'gridwidth': 0.5,
            'range': [0, df['influence_count'].max() * 1.15]
        },
        legend={
            'title': '',
            'font': {'size': 10, 'family': 'Times New Roman'},
            'x': 0.02,
            'y': 0.98,
            'bgcolor': 'rgba(255, 255, 255, 0.9)',
            'bordercolor': '#333333',
            'borderwidth': 1
        },
        hovermode='closest',
        paper_bgcolor='white',
        plot_bgcolor='white',
        margin={'l': 80, 'r': 40, 't': 80, 'b': 80},
        height=500,
        width=1000
    )
    
    # Add annotation for peak value (ensures it's visible even if beyond 2030)
    max_idx = df['influence_count'].idxmax()
    max_year = df.loc[max_idx, 'year']
    max_count = df.loc[max_idx, 'influence_count']
    fig.add_annotation(
        x=max_year,
        y=max_count,
        text=f'Peak: {max_count}',
        showarrow=True,
        arrowhead=2,
        arrowsize=1,
        arrowwidth=1.5,
        arrowcolor='#333333',
        font=dict(size=10, color='#333333'),
        bgcolor='white',
        bordercolor='#333333',
        borderwidth=1
    )
    
    # Create output folder
    output_folder = 'output'
    os.makedirs(output_folder, exist_ok=True)
    
    # Build paths
    html_path = os.path.join(output_folder, output_file)
    
    # Save HTML (interactive)
    fig.write_html(html_path, include_plotlyjs='cdn')
    print(f"Interactive HTML saved to: {html_path}")
    
    print("\nInteractive features available in HTML:")
    print("- Hover over data points to see details (blue border, white background)")
    print("- Scroll to zoom in/out (all data including post-2030 visible)")
    print("- Click and drag to pan")
    print("- Click legend items to toggle visibility")
    print("- Double-click legend to isolate trace")
    
    return fig

def create_hover_text(row):
    """Create custom hover text with song details for a single row."""
    songs = parse_details(row['details'])
    song_list = '<br>'.join([f'• {song}' for song in songs[:5]])
    if len(songs) > 5:
        song_list += f'<br>• ... and {len(songs) - 5} more'
    
    return f"""<b>Year:</b> {row['year']}<br>
<b>Influence Count:</b> {row['influence_count']}<br>
<br>
<b>Influenced Works:</b><br>
{song_list}"""

def print_statistics(df):
    """Print key statistics about the influence data."""
    print("\n" + "="*60)
    print("Oceanus Folk Influence Statistics")
    print("="*60)
    
    print(f"\nTime Range: {df['year'].min()} - {df['year'].max()}")
    print(f"Total Years with Data: {len(df)}")
    print(f"Total Influence Events: {df['influence_count'].sum()}")
    
    print(f"\nMean Influences per Year: {df['influence_count'].mean():.2f}")
    print(f"Median Influences per Year: {df['influence_count'].median():.2f}")
    print(f"Standard Deviation: {df['influence_count'].std():.2f}")
    
    print(f"\nMinimum: {df['influence_count'].min()} (Year: {df.loc[df['influence_count'].idxmin(), 'year']})")
    print(f"Maximum: {df['influence_count'].max()} (Year: {df.loc[df['influence_count'].idxmax(), 'year']})")
    
    # MODIFIED: Peak Phase calculation ONLY for 2023-2030 (but data beyond 2030 still exists)
    early_phase = df[(df['year'] >= 2004) & (df['year'] <= 2016)]['influence_count'].mean()
    growth_phase = df[(df['year'] >= 2017) & (df['year'] <= 2022)]['influence_count'].mean()
    peak_phase = df[(df['year'] >= 2023) & (df['year'] <= 2030)]['influence_count'].mean()  # ONLY up to 2030
    
    print(f"\nPhase Analysis:")
    print(f"  Early Phase (2004-2016) Average: {early_phase:.2f}")
    print(f"  Growth Phase (2017-2022) Average: {growth_phase:.2f}")
    print(f"  Peak Phase (2023-2030) Average: {peak_phase:.2f}")
    
    # Only calculate growth if peak phase has data
    if early_phase > 0 and not pd.isna(peak_phase):
        growth = (peak_phase/early_phase - 1) * 100
        print(f"\n  Growth from Early to Peak Phase: {growth:.1f}%")
    else:
        print("\n  Cannot calculate growth (Peak Phase data missing)")

def main():
    # Load data
    df = load_influence_data('cleaned_influence_by_year.csv')
    
    # Print statistics
    print_statistics(df)
    
    # Create Plotly visualization
    plot_time_series_plotly(df, 'task2-1_influence_timeline.html')
    
    print("\n" + "="*60)
    print("Visualization Complete")
    print("="*60)

if __name__ == '__main__':
    main()