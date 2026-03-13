import React, { useRef, useEffect } from 'react';

const WebcamFeed = React.forwardRef(({ onAlert }, ref) => {
  const videoRef = useRef(null);

  useEffect(() => {
    const startWebcam = async () => {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({
          video: { width: 640, height: 480 }
        });
        if (videoRef.current) {
          videoRef.current.srcObject = stream;
        }
      } catch (error) {
        console.error('Error accessing webcam:', error);
        onAlert('Unable to access webcam');
      }
    };

    startWebcam();
  }, [onAlert]);

  return (
    <div className="webcam-feed">
      <video ref={videoRef} autoPlay playsInline></video>
    </div>
  );
});

WebcamFeed.displayName = 'WebcamFeed';

export default WebcamFeed;
