import React from 'react';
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
  fg_pct: number;
  ft_pct: number;
  three_pm: number;
}

const PlayerTable: React.FC = () => {
  const players: Player[] = playersData;

  return (
    <div className="player-table-container">
      <h1>NBA Player Projections 2025-2026</h1>
      <table className="player-table">
        <thead>
          <tr>
            <th>Name</th>
            <th>Pos</th>
            <th>Age</th>
            <th>Team</th>
            <th>GP</th>
            <th>MPG</th>
            <th>PTS</th>
            <th>REB</th>
            <th>AST</th>
            <th>STL</th>
            <th>BLK</th>
            <th>FG%</th>
            <th>FT%</th>
            <th>3PM</th>
          </tr>
        </thead>
        <tbody>
          {players.map((player, index) => (
            <tr key={index}>
              <td className="player-name">{player.name}</td>
              <td>{player.position}</td>
              <td>{player.age}</td>
              <td>{player.team}</td>
              <td>{player.gp}</td>
              <td>{player.mpg.toFixed(1)}</td>
              <td>{player.pts.toFixed(1)}</td>
              <td>{player.reb.toFixed(1)}</td>
              <td>{player.ast.toFixed(1)}</td>
              <td>{player.stl.toFixed(1)}</td>
              <td>{player.blk.toFixed(1)}</td>
              <td>{player.fg_pct.toFixed(1)}%</td>
              <td>{player.ft_pct.toFixed(1)}%</td>
              <td>{player.three_pm.toFixed(1)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default PlayerTable;
