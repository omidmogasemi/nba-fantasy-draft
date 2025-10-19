import React, { useMemo } from 'react';
import playersData from '../data/players.json';
import './PlayerTable.css';

interface Player {
  name: string;
  position: string;
  age: number;
  team: string;
  gp: number;
  mpg: number;
  pts: number;
  reb: number;
  ast: number;
  stl: number;
  blk: number;
  to: number;
  fg_pct: number;
  ft_pct: number;
  three_pm: number;
}

interface PlayerWithFantasy extends Player {
  fantasyScore: number;
}

const calculateFantasyScore = (player: Player): number => {
  // Fantasy scoring: pts(1) + reb(1.2) + ast(1.5) + stl(3) + blk(3) + to(-1) + 3pm(0.5)
  return (
    player.pts * 1 +
    player.reb * 1.2 +
    player.ast * 1.5 +
    player.stl * 3 +
    player.blk * 3 +
    player.to * -1 +
    player.three_pm * 0.5
  );
};

const PlayerTable: React.FC = () => {
  const sortedPlayers: PlayerWithFantasy[] = useMemo(() => {
    const playersWithScores = (playersData as Player[])
      .filter(player => player.gp > 10 && player.mpg > 10)
      .map(player => ({
        ...player,
        fantasyScore: calculateFantasyScore(player)
      }));

    return playersWithScores.sort((a, b) => b.fantasyScore - a.fantasyScore);
  }, []);

  return (
    <div className="player-table-container">
      <h1>NBA Player Projections 2025-2026</h1>
      <table className="player-table">
        <thead>
          <tr>
            <th>Rank</th>
            <th>Name</th>
            <th>Pos</th>
            <th>Age</th>
            <th>Team</th>
            <th>GP</th>
            <th>MPG</th>
            <th className="fantasy-score">Fantasy Score</th>
            <th>PTS</th>
            <th>REB</th>
            <th>AST</th>
            <th>STL</th>
            <th>BLK</th>
            <th>TO</th>
            <th>3PM</th>
          </tr>
        </thead>
        <tbody>
          {sortedPlayers.map((player, index) => (
            <tr key={index}>
              <td className="rank">{index + 1}</td>
              <td className="player-name">{player.name}</td>
              <td>{player.position}</td>
              <td>{player.age}</td>
              <td>{player.team}</td>
              <td>{player.gp}</td>
              <td>{player.mpg.toFixed(1)}</td>
              <td className="fantasy-score">{player.fantasyScore.toFixed(1)}</td>
              <td>{player.pts.toFixed(1)}</td>
              <td>{player.reb.toFixed(1)}</td>
              <td>{player.ast.toFixed(1)}</td>
              <td>{player.stl.toFixed(1)}</td>
              <td>{player.blk.toFixed(1)}</td>
              <td>{player.to.toFixed(1)}</td>
              <td>{player.three_pm.toFixed(1)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default PlayerTable;
