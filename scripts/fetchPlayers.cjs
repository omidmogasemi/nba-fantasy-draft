const fs = require('fs');
const https = require('https');

const fetchNBAStats = () => {
  const url = 'https://stats.nba.com/stats/leaguedashplayerstats?College=&Conference=&Country=&DateFrom=&DateTo=&Division=&DraftPick=&DraftYear=&GameScope=&GameSegment=&Height=&LastNGames=0&LeagueID=00&Location=&MeasureType=Base&Month=0&OpponentTeamID=0&Outcome=&PORound=0&PaceAdjust=N&PerMode=PerGame&Period=0&PlayerExperience=&PlayerPosition=&PlusMinus=N&Rank=N&Season=2024-25&SeasonSegment=&SeasonType=Regular%20Season&ShotClockRange=&StarterBench=&TeamID=0&TwoWay=0&VsConference=&VsDivision=&Weight=';

  const options = {
    headers: {
      'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
      'Referer': 'https://stats.nba.com/',
      'Accept': 'application/json',
      'x-nba-stats-origin': 'stats',
      'x-nba-stats-token': 'true'
    }
  };

  https.get(url, options, (res) => {
    let data = '';

    res.on('data', (chunk) => {
      data += chunk;
    });

    res.on('end', () => {
      try {
        const json = JSON.parse(data);
        const headers = json.resultSets[0].headers;
        const rows = json.resultSets[0].rowSet;

        // Map headers to indices
        const getIndex = (name) => headers.indexOf(name);

        const players = rows
          .filter(row => row[getIndex('GP')] >= 5) // Only players with 5+ games
          .map(row => ({
            name: row[getIndex('PLAYER_NAME')],
            position: row[getIndex('PLAYER_POSITION')] || 'N/A',
            age: row[getIndex('AGE')] || 0,
            team: row[getIndex('TEAM_ABBREVIATION')],
            gp: row[getIndex('GP')],
            mpg: parseFloat(row[getIndex('MIN')].toFixed(1)),
            pts: parseFloat(row[getIndex('PTS')].toFixed(1)),
            reb: parseFloat(row[getIndex('REB')].toFixed(1)),
            ast: parseFloat(row[getIndex('AST')].toFixed(1)),
            stl: parseFloat(row[getIndex('STL')].toFixed(1)),
            blk: parseFloat(row[getIndex('BLK')].toFixed(1)),
            to: parseFloat(row[getIndex('TOV')].toFixed(1)),
            fg_pct: parseFloat((row[getIndex('FG_PCT')] * 100).toFixed(1)),
            ft_pct: parseFloat((row[getIndex('FT_PCT')] * 100).toFixed(1)),
            three_pm: parseFloat(row[getIndex('FG3M')].toFixed(1))
          }));

        // Write to file
        const outputPath = './src/data/players.json';
        fs.writeFileSync(outputPath, JSON.stringify(players, null, 2));
        console.log(`Successfully fetched ${players.length} players!`);
        console.log(`Data written to ${outputPath}`);
      } catch (error) {
        console.error('Error parsing data:', error.message);
      }
    });
  }).on('error', (err) => {
    console.error('Error fetching data:', err.message);
  });
};

fetchNBAStats();
