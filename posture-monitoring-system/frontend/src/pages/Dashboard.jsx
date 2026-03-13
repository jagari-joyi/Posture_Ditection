import React, { useState, useEffect } from 'react';
import ProgressChart from '../components/ProgressChart';

function Dashboard() {
  const [dashboardData, setDashboardData] = useState(null);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        const response = await fetch('/api/dashboard/progress');
        const data = await response.json();
        setDashboardData(data);
      } catch (error) {
        console.error('Error fetching dashboard data:', error);
      }
    };

    fetchDashboardData();
  }, []);

  return (
    <div className="dashboard">
      <h1>Your Progress</h1>
      {dashboardData && <ProgressChart data={dashboardData} />}
    </div>
  );
}

export default Dashboard;
