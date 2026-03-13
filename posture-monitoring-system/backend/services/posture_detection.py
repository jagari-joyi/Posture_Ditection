import mediapipe as mp
from utils import posture_score

class PostureDetector:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose()

    def detect_posture(self, frame):
        """Detect posture from a video frame"""
        try:
            results = self.pose.process(frame)
            if results.pose_landmarks:
                score = posture_score.calculate_posture_score(results.pose_landmarks)
                return {
                    'status': 'success',
                    'score': score,
                    'landmarks': results.pose_landmarks
                }
            return {'status': 'no_person_detected'}
        except Exception as e:
            return {'status': 'error', 'message': str(e)}

detector = PostureDetector()

def detect_posture(frame_data):
    """Wrapper function for posture detection"""
    return detector.detect_posture(frame_data)
