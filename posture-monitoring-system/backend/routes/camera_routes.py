from flask import Blueprint, jsonify, request
from services import posture_detection

bp = Blueprint('camera', __name__, url_prefix='/api/camera')

@bp.route('/analyze', methods=['POST'])
def analyze_posture():
    """Analyze posture from video frame"""
    try:
        data = request.get_json()
        frame_data = data.get('frame')
        result = posture_detection.detect_posture(frame_data)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/stream', methods=['GET'])
def stream():
    """Stream video with posture detection"""
    return jsonify({'message': 'Streaming endpoint'}), 200
