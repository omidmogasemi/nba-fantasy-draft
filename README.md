# NBA Fantasy Draft

A React app that displays NBA player statistics and fantasy projections for the 2024-25 season.

## Features

- Displays all NBA players with 10+ games played and 10+ minutes per game
- Shows projected fantasy scores based on custom scoring system
- Real-time stats from the 2024-25 NBA season
- Sortable table ranked by fantasy score

## Fantasy Scoring System

- Points: 1 pt
- Rebounds: 1.2 pts
- Assists: 1.5 pts
- Steals: 3 pts
- Blocks: 3 pts
- Turnovers: -1 pt
- 3-pointers made: 0.5 pts

## Getting Started

### Prerequisites

- Node.js (v16 or higher)
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Start the development server:
```bash
npm run dev
```

3. Open your browser to the local URL shown (typically http://localhost:5173)

## Updating Player Data

Player data is fetched from Basketball Reference and stored in `src/data/players.json`.

To refresh the data:

1. Install Python dependencies:
```bash
python3 -m venv venv
source venv/bin/activate
pip install pandas lxml html5lib
```

2. Run the fetch script:
```bash
python scripts/fetch_with_pandas.py
```

3. Clean up duplicates (for players traded mid-season):
```bash
python scripts/clean_duplicates.py
```

## Project Structure

- `src/components/PlayerTable.tsx` - Main table component displaying player stats
- `src/data/players.json` - NBA player statistics data
- `scripts/fetch_with_pandas.py` - Script to fetch latest player data
- `scripts/clean_duplicates.py` - Script to remove duplicate player entries

## Build

To build for production:

```bash
npm run build
```

To preview the production build:

```bash
npm run preview
```
