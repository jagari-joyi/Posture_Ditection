from flask import Flask, jsonify, request
import os

app = Flask(__name__)

# Enable CORS manually
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'message': 'Posture Monitoring API is running'}), 200

@app.route('/', methods=['GET'])
def index():
    return jsonify({'message': 'Posture Monitoring System API', 'version': '1.0.0'}), 200

@app.route('/api/camera/analyze', methods=['POST'])
def analyze_posture():
    """Analyze posture from video frame"""
    try:
        return jsonify({'status': 'success', 'score': 85, 'message': 'Posture analysis complete'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/dashboard/progress', methods=['GET'])
def get_progress():
    """Get user progress data"""
    return jsonify({
        'focus_time': 120,
        'breaks_taken': 2,
        'posture_quality': 82.5,
        'daily_scores': [
            {'date': '2026-03-07', 'score': 75},
            {'date': '2026-03-08', 'score': 78},
            {'date': '2026-03-09', 'score': 82},
            {'date': '2026-03-10', 'score': 80},
            {'date': '2026-03-11', 'score': 85},
            {'date': '2026-03-12', 'score': 83},
            {'date': '2026-03-13', 'score': 87}
        ]
    }), 200

@app.route('/api/dashboard/summary', methods=['GET'])
def get_summary():
    """Get daily summary"""
    return jsonify({
        'date': '2026-03-13',
        'total_focus_time': 120,
        'break_count': 3,
        'average_posture': 82.5,
        'alerts': 2
    }), 200

@app.route('/api/quiz/questions', methods=['GET'])
def get_questions():
    """Get quiz questions"""
    return jsonify([
        {
            'id': 1,
            'question': 'What is the correct sitting posture?',
            'options': [
                {'text': 'Back straight, shoulders relaxed, feet flat', 'isCorrect': True},
                {'text': 'Slouching, head forward', 'isCorrect': False},
                {'text': 'Leaning back excessively', 'isCorrect': False}
            ]
        },
        {
            'id': 2,
            'question': 'How often should you take breaks during work?',
            'options': [
                {'text': 'Never', 'isCorrect': False},
                {'text': 'Every hour', 'isCorrect': True},
                {'text': 'Only when tired', 'isCorrect': False}
            ]
        },
        {
            'id': 3,
            'question': 'What is the 20-20-20 rule?',
            'options': [
                {'text': 'Every 20 minutes, look at something 20 feet away for 20 seconds', 'isCorrect': True},
                {'text': 'Work for 20 hours straight', 'isCorrect': False},
                {'text': 'Take 20 minute breaks', 'isCorrect': False}
            ]
        }
    ]), 200

@app.route('/api/quiz/submit', methods=['POST'])
def submit_answer():
    """Submit quiz answer"""
    data = request.get_json()
    return jsonify({'message': 'Answer submitted', 'success': True}), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
