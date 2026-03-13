import React, { useState, useRef, useEffect } from 'react';
import WebcamFeed from '../components/WebcamFeed';
import AlertBox from '../components/AlertBox';

function CameraPage() {
  const [alert, setAlert] = useState(null);
  const webcamRef = useRef(null);

  const handlePostureAlert = (message) => {
    setAlert(message);
    setTimeout(() => setAlert(null), 5000);
  };

  return (
    <div className="camera-page">
      <h1>Posture Monitoring</h1>
      <WebcamFeed ref={webcamRef} onAlert={handlePostureAlert} />
      {alert && <AlertBox message={alert} />}
    </div>
  );
}

export default CameraPage;
