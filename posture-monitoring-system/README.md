# Posture Monitoring System

A comprehensive web application designed to monitor and improve user posture during work sessions using computer vision and real-time feedback.

## Features

- **Real-time Posture Detection**: Uses MediaPipe for accurate pose estimation
- **Eye Strain Monitoring**: Tracks eye distance and provides break reminders
- **Focus Tracking**: Monitors work sessions and break patterns
- **Interactive Dashboard**: Visual representation of daily progress
- **Posture Quiz**: Educational quiz about proper posture
- **WhatsApp Alerts**: Real-time notifications for posture issues
- **Session Tracking**: Logs all user activities and metrics

## Project Structure

```
posture-monitoring-system/
├── frontend/              # React-based web interface
├── backend/               # Flask API server
├── ai_models/             # Computer vision models
├── database/              # Database configuration and models
├── quizzes/               # Quiz data and questions
├── utils/                 # Utility functions
├── reports/               # Daily summary reports
└── .env                   # Environment configuration
```

## Tech Stack

### Frontend
- React 18
- React Router DOM
- CSS3

### Backend
- Flask / Flask-CORS
- MediaPipe
- OpenCV
- SQLAlchemy
- Twilio (WhatsApp)

### Database
- SQLite / PostgreSQL
- SQLAlchemy ORM

### AI/ML
- MediaPipe Pose
- NumPy

## Installation

### Prerequisites
- Python 3.8+
- Node.js 14+
- Git

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables in `.env`:
```
DATABASE_URL=sqlite:///posture.db
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_WHATSAPP_NUMBER=your_number
```

5. Run the Flask server:
```bash
python app.py
```

The backend will start on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The frontend will start on `http://localhost:3000`

## Usage

1. Open the application in your browser at `http://localhost:3000`
2. Grant camera permissions when prompted
3. The system will begin monitoring your posture in real-time
4. Check your dashboard for progress tracking
5. Take the posture quiz to learn best practices

## API Endpoints

### Camera Routes
- `POST /api/camera/analyze` - Analyze posture from frame
- `GET /api/camera/stream` - Stream video with detection

### Dashboard Routes
- `GET /api/dashboard/progress` - Get user progress data
- `GET /api/dashboard/summary` - Get daily summary

### Quiz Routes
- `GET /api/quiz/questions` - Get quiz questions
- `POST /api/quiz/submit` - Submit quiz answers

## Key Components

### Backend Services
- **posture_detection.py**: Detects posture using MediaPipe
- **eye_distance.py**: Calculates eye distance and strain
- **focus_tracker.py**: Tracks focus time and breaks
- **whatsapp_service.py**: Sends WhatsApp alerts

### Frontend Components
- **CameraPage**: Main monitoring interface
- **Dashboard**: Progress visualization
- **QuizPage**: Interactive posture quiz
- **WebcamFeed**: Video stream component
- **AlertBox**: Alert notifications

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, email support@postureapp.com or open an issue on GitHub.

## Acknowledgments

- MediaPipe for pose detection models
- Twilio for WhatsApp integration
- React community for excellent documentation
