import mediapipe as mp
import cv2

class MediaPipeUtils:
    def __init__(self):
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_pose = mp.solutions.pose

    def draw_landmarks(self, frame, results):
        """Draw pose landmarks on frame"""
        if results.pose_landmarks:
            self.mp_drawing.draw_landmarks(
                frame,
                results.pose_landmarks,
                self.mp_pose.POSE_CONNECTIONS
            )
        return frame

    def get_landmark_by_index(self, landmarks, index):
        """Get specific landmark by index"""
        if landmarks and index < len(landmarks):
            return landmarks[index]
        return None

utils = MediaPipeUtils()
