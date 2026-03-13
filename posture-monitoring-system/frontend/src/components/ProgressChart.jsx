import React from 'react';

function ProgressChart({ data }) {
  return (
    <div className="progress-chart">
      <h2>Weekly Progress</h2>
      <div className="chart-container">
        {data.dailyScores && data.dailyScores.map((day, idx) => (
          <div key={idx} className="chart-bar">
            <div className="bar" style={{ height: `${day.score}%` }}></div>
            <label>{day.date}</label>
          </div>
        ))}
      </div>
    </div>
  );
}

export default ProgressChart;
