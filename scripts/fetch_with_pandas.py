#!/usr/bin/env python3
import json
import re

try:
    import pandas as pd
except ImportError:
    print("pandas not installed. Installing...")
    import subprocess
    subprocess.check_call(['pip', 'install', 'pandas', 'lxml', 'html5lib'])
    import pandas as pd

def fetch_nba_players():
    """Fetch all NBA players from Basketball Reference"""

    url = "https://www.basketball-reference.com/leagues/NBA_2025_per_game.html"

    try:
        print("Fetching data from Basketball Reference...")

        # Read all tables from the page
        tables = pd.read_html(url, header=0)

        # The per game stats table should be the first one
        df = tables[0]

        # Clean up the data
        # Remove header rows that appear in the middle of the table
        df = df[df['Player'] != 'Player']

        # Remove rows with missing data
        df = df.dropna(subset=['Player', 'G'])

        # Filter players with 5+ games
        df['G'] = pd.to_numeric(df['G'], errors='coerce')
        df = df[df['G'] >= 5]

        players = []
        for _, row in df.iterrows():
            try:
                player = {
                    'name': str(row['Player']),
                    'position': str(row.get('Pos', 'N/A')),
                    'age': int(float(row.get('Age', 0))) if pd.notna(row.get('Age')) else 0,
                    'team': str(row.get('Tm', 'N/A')),
                    'gp': int(float(row.get('G', 0))),
                    'mpg': round(float(row.get('MP', 0)), 1) if pd.notna(row.get('MP')) else 0,
                    'pts': round(float(row.get('PTS', 0)), 1) if pd.notna(row.get('PTS')) else 0,
                    'reb': round(float(row.get('TRB', 0)), 1) if pd.notna(row.get('TRB')) else 0,
                    'ast': round(float(row.get('AST', 0)), 1) if pd.notna(row.get('AST')) else 0,
                    'stl': round(float(row.get('STL', 0)), 1) if pd.notna(row.get('STL')) else 0,
                    'blk': round(float(row.get('BLK', 0)), 1) if pd.notna(row.get('BLK')) else 0,
                    'to': round(float(row.get('TOV', 0)), 1) if pd.notna(row.get('TOV')) else 0,
                    'fg_pct': round(float(row.get('FG%', 0)) * 100, 1) if pd.notna(row.get('FG%')) else 0,
                    'ft_pct': round(float(row.get('FT%', 0)) * 100, 1) if pd.notna(row.get('FT%')) else 0,
                    'three_pm': round(float(row.get('3P', 0)), 1) if pd.notna(row.get('3P')) else 0
                }
                players.append(player)
            except Exception as e:
                print(f"Error processing player {row.get('Player', 'Unknown')}: {e}")
                continue

        # Write to JSON
        output_path = 'src/data/players.json'
        with open(output_path, 'w') as f:
            json.dump(players, f, indent=2)

        print(f"✓ Successfully fetched {len(players)} players!")
        print(f"✓ Data written to {output_path}")
        print(f"\nSample players: {', '.join([p['name'] for p in players[:5]])}")

    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    fetch_nba_players()
