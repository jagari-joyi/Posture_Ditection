import mediapipe as mp
import numpy as np

class PostureModel:
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            smooth_landmarks=True
        )

    def predict(self, frame):
        """Predict posture from frame"""
        results = self.pose.process(frame)
        return results

    def get_landmarks(self, results):
        """Extract landmarks from pose detection"""
        if results.pose_landmarks:
            return results.pose_landmarks
        return None

model = PostureModel()

def predict_posture(frame):
    return model.predict(frame)
