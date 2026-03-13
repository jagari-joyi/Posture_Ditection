from flask import Blueprint, jsonify, request
import json

bp = Blueprint('quiz', __name__, url_prefix='/api/quiz')

@bp.route('/questions', methods=['GET'])
def get_questions():
    """Get quiz questions"""
    try:
        with open('../quizzes/posture_questions.json', 'r') as f:
            questions = json.load(f)
        return jsonify(questions), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/submit', methods=['POST'])
def submit_answer():
    """Submit quiz answer"""
    try:
        data = request.get_json()
        question_id = data.get('question_id')
        answer = data.get('answer')
        return jsonify({'message': 'Answer submitted'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
