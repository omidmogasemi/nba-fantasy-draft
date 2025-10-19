#!/usr/bin/env python3
import json

def clean_duplicates():
    """Remove duplicate players, keeping the one with most games played"""

    with open('src/data/players.json', 'r') as f:
        players = json.load(f)

    # Group by player name
    player_dict = {}
    for player in players:
        name = player['name']
        # Keep player with most games, or if tied, keep first one
        if name not in player_dict or player['gp'] > player_dict[name]['gp']:
            player_dict[name] = player

    # Convert back to list and fix team names
    cleaned_players = []
    for player in player_dict.values():
        # Fix team abbreviation (N/A usually means they played for multiple teams)
        if player['team'] == 'N/A':
            player['team'] = 'TOT'
        cleaned_players.append(player)

    # Sort by name for consistency
    cleaned_players.sort(key=lambda x: x['name'])

    # Write back
    with open('src/data/players.json', 'w') as f:
        json.dump(cleaned_players, f, indent=2)

    print(f"✓ Cleaned data: {len(cleaned_players)} unique players")
    print(f"✓ Removed {len(players) - len(cleaned_players)} duplicates")

if __name__ == '__main__':
    clean_duplicates()
