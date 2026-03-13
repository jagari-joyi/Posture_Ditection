import numpy as np
import math

class EyeDistanceModel:
    def __init__(self):
        self.threshold = 0.05

    def calculate_distance(self, landmarks):
        """Calculate eye distance from landmarks"""
        if landmarks:
            left_eye = landmarks[2]
            right_eye = landmarks[5]
            
            distance = math.sqrt(
                (left_eye.x - right_eye.x) ** 2 +
                (left_eye.y - right_eye.y) ** 2 +
                (left_eye.z - right_eye.z) ** 2
            )
            return distance
        return 0

    def is_eye_strain(self, distance):
        """Detect eye strain based on distance"""
        return distance < self.threshold

model = EyeDistanceModel()
