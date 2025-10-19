#!/usr/bin/env python3
import json
import urllib.request
import re
from html.parser import HTMLParser

class NBATableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_table = False
        self.in_tbody = False
        self.in_row = False
        self.in_cell = False
        self.current_tag = None
        self.current_row = []
        self.headers = []
        self.rows = []
        self.cell_data = ''

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)

        if tag == 'table' and attrs_dict.get('id') == 'per_game_stats':
            self.in_table = True
        elif self.in_table and tag == 'thead':
            self.in_header = True
        elif self.in_table and tag == 'tbody':
            self.in_tbody = True
        elif self.in_tbody and tag == 'tr' and attrs_dict.get('class', '').find('thead') == -1:
            self.in_row = True
            self.current_row = []
        elif self.in_row and tag in ['th', 'td']:
            self.in_cell = True
            self.current_tag = attrs_dict.get('data-stat', '')
            self.cell_data = ''

    def handle_endtag(self, tag):
        if tag == 'table':
            self.in_table = False
        elif tag == 'tbody':
            self.in_tbody = False
        elif tag == 'tr' and self.in_row:
            if self.current_row and len(self.current_row) > 5:  # Valid row
                self.rows.append(self.current_row)
            self.in_row = False
        elif tag in ['th', 'td'] and self.in_cell:
            self.current_row.append({'stat': self.current_tag, 'value': self.cell_data.strip()})
            self.in_cell = False

    def handle_data(self, data):
        if self.in_cell:
            self.cell_data += data

def fetch_basketball_reference():
    """Fetch player stats from Basketball Reference"""

    url = "https://www.basketball-reference.com/leagues/NBA_2025_per_game.html"

    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
    }

    try:
        print("Fetching data from Basketball Reference...")
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=30) as response:
            html = response.read().decode('utf-8')

        parser = NBATableParser()
        parser.feed(html)

        players = []
        for row in parser.rows:
            row_dict = {item['stat']: item['value'] for item in row}

            # Skip if missing key fields or is a header row
            if not row_dict.get('player') or row_dict.get('player') == 'Player':
                continue

            # Only include players with 5+ games
            gp = row_dict.get('g', '0')
            if not gp or gp == '' or int(float(gp)) < 5:
                continue

            try:
                player = {
                    'name': row_dict.get('player', 'Unknown'),
                    'position': row_dict.get('pos', 'N/A'),
                    'age': int(float(row_dict.get('age', 0))) if row_dict.get('age') else 0,
                    'team': row_dict.get('team_id', 'N/A'),
                    'gp': int(float(row_dict.get('g', 0))),
                    'mpg': round(float(row_dict.get('mp_per_g', 0)), 1),
                    'pts': round(float(row_dict.get('pts_per_g', 0)), 1),
                    'reb': round(float(row_dict.get('trb_per_g', 0)), 1),
                    'ast': round(float(row_dict.get('ast_per_g', 0)), 1),
                    'stl': round(float(row_dict.get('stl_per_g', 0)), 1),
                    'blk': round(float(row_dict.get('blk_per_g', 0)), 1),
                    'to': round(float(row_dict.get('tov_per_g', 0)), 1),
                    'fg_pct': round(float(row_dict.get('fg_pct', 0)) * 100, 1) if row_dict.get('fg_pct') else 0,
                    'ft_pct': round(float(row_dict.get('ft_pct', 0)) * 100, 1) if row_dict.get('ft_pct') else 0,
                    'three_pm': round(float(row_dict.get('fg3_per_g', 0)), 1)
                }
                players.append(player)
            except (ValueError, TypeError) as e:
                print(f"Skipping player due to parsing error: {row_dict.get('player', 'Unknown')}")
                continue

        # Write to JSON
        output_path = 'src/data/players.json'
        with open(output_path, 'w') as f:
            json.dump(players, f, indent=2)

        print(f"✓ Successfully fetched {len(players)} players!")
        print(f"✓ Data written to {output_path}")

    except Exception as e:
        print(f"✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    fetch_basketball_reference()
