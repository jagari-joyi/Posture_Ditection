from flask import Blueprint, jsonify
from services import focus_tracker

bp = Blueprint('dashboard', __name__, url_prefix='/api/dashboard')

@bp.route('/progress', methods=['GET'])
def get_progress():
    """Get user progress data"""
    try:
        progress_data = focus_tracker.get_progress()
        return jsonify(progress_data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/summary', methods=['GET'])
def get_summary():
    """Get daily summary"""
    try:
        summary = focus_tracker.get_daily_summary()
        return jsonify(summary), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500
