#!/bin/bash

# Posture Monitoring System Startup Script

echo "Starting Posture Monitoring System..."

# Check if running on Windows (Git Bash or WSL)
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    echo "Windows system detected"
    # Start backend
    echo "Starting backend server..."
    cd backend
    python -m venv venv
    source venv/Scripts/activate
    pip install -r requirements.txt
    start python app.py
    cd ..
    
    # Start frontend
    echo "Starting frontend..."
    cd frontend
    npm install
    start npm start
    cd ..
else
    # Linux/macOS
    echo "Linux/macOS system detected"
    
    # Start backend
    echo "Starting backend server..."
    cd backend
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python app.py &
    BACKEND_PID=$!
    cd ..
    
    # Start frontend
    echo "Starting frontend..."
    cd frontend
    npm install
    npm start &
    FRONTEND_PID=$!
    cd ..
    
    echo "System started successfully!"
    echo "Backend PID: $BACKEND_PID"
    echo "Frontend PID: $FRONTEND_PID"
    
    # Wait for both processes
    wait $BACKEND_PID $FRONTEND_PID
fi

echo "Posture Monitoring System is now running!"
echo "Access the application at http://localhost:3000"
