#!/usr/bin/env python3
import json
import requests
import time

def fetch_nba_players():
    """Fetch all NBA players' stats for 2024-25 season"""

    url = "https://stats.nba.com/stats/leaguedashplayerstats"

    params = {
        'College': '',
        'Conference': '',
        'Country': '',
        'DateFrom': '',
        'DateTo': '',
        'Division': '',
        'DraftPick': '',
        'DraftYear': '',
        'GameScope': '',
        'GameSegment': '',
        'Height': '',
        'LastNGames': '0',
        'LeagueID': '00',
        'Location': '',
        'MeasureType': 'Base',
        'Month': '0',
        'OpponentTeamID': '0',
        'Outcome': '',
        'PORound': '0',
        'PaceAdjust': 'N',
        'PerMode': 'PerGame',
        'Period': '0',
        'PlayerExperience': '',
        'PlayerPosition': '',
        'PlusMinus': 'N',
        'Rank': 'N',
        'Season': '2024-25',
        'SeasonSegment': '',
        'SeasonType': 'Regular Season',
        'ShotClockRange': '',
        'StarterBench': '',
        'TeamID': '0',
        'TwoWay': '0',
        'VsConference': '',
        'VsDivision': '',
        'Weight': ''
    }

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Referer': 'https://stats.nba.com/',
        'Accept': 'application/json',
        'x-nba-stats-origin': 'stats',
        'x-nba-stats-token': 'true',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br'
    }

    try:
        print("Fetching NBA player data...")
        time.sleep(1)  # Be polite to the API
        response = requests.get(url, params=params, headers=headers, timeout=90)
        response.raise_for_status()

        data = response.json()
        headers_list = data['resultSets'][0]['headers']
        rows = data['resultSets'][0]['rowSet']

        # Create index mapping
        idx = {h: headers_list.index(h) for h in headers_list}

        players = []
        for row in rows:
            # Only include players with 5+ games played
            if row[idx['GP']] < 5:
                continue

            player = {
                'name': row[idx['PLAYER_NAME']],
                'position': row[idx.get('PLAYER_POSITION', idx['PLAYER_NAME'])] if 'PLAYER_POSITION' in idx else 'N/A',
                'age': int(row[idx['AGE']]) if row[idx['AGE']] else 0,
                'team': row[idx['TEAM_ABBREVIATION']],
                'gp': int(row[idx['GP']]),
                'mpg': round(float(row[idx['MIN']]), 1),
                'pts': round(float(row[idx['PTS']]), 1),
                'reb': round(float(row[idx['REB']]), 1),
                'ast': round(float(row[idx['AST']]), 1),
                'stl': round(float(row[idx['STL']]), 1),
                'blk': round(float(row[idx['BLK']]), 1),
                'to': round(float(row[idx['TOV']]), 1),
                'fg_pct': round(float(row[idx['FG_PCT']]) * 100, 1) if row[idx['FG_PCT']] else 0,
                'ft_pct': round(float(row[idx['FT_PCT']]) * 100, 1) if row[idx['FT_PCT']] else 0,
                'three_pm': round(float(row[idx['FG3M']]), 1)
            }
            players.append(player)

        # Write to JSON file
        output_path = 'src/data/players.json'
        with open(output_path, 'w') as f:
            json.dump(players, f, indent=2)

        print(f"✓ Successfully fetched {len(players)} players!")
        print(f"✓ Data written to {output_path}")

    except requests.exceptions.Timeout:
        print("✗ Request timed out. The NBA API is slow, please try again.")
    except requests.exceptions.RequestException as e:
        print(f"✗ Error fetching data: {e}")
    except Exception as e:
        print(f"✗ Error processing data: {e}")

if __name__ == '__main__':
    fetch_nba_players()
