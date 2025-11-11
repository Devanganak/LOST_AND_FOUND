import React from 'react';
import { useNavigate } from 'react-router-dom';
import './HomePage.css';

function HomePage() {
  const navigate = useNavigate();

  return (
    <div className="home-container">
      <div className="home-card">
        <h1>🎒 <span>Digital Lost & Found</span></h1>
        <p>Report or find lost items on your campus, mall, or office.</p>
        <button className="home-btn" onClick={() => navigate('/report')}>➕ Report Item</button>
        <button className="home-btn" onClick={() => navigate('/view')}>🔍 View Items</button>
      </div>
    </div>
  );
}

export default HomePage;
