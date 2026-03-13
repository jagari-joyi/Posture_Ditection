import React from 'react';
import { Link } from 'react-router-dom';

function Navbar() {
  return (
    <nav className="navbar">
      <div className="navbar-brand">
        <h1>Posture Monitor</h1>
      </div>
      <ul className="nav-links">
        <li><Link to="/">Camera</Link></li>
        <li><Link to="/dashboard">Dashboard</Link></li>
        <li><Link to="/quiz">Quiz</Link></li>
      </ul>
    </nav>
  );
}

export default Navbar;
