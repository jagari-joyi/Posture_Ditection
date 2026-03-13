import math

def calculate_eye_distance(landmarks):
    """Calculate distance between eyes from pose landmarks"""
    try:
        if landmarks:
            left_eye = landmarks[2]  # Left eye landmark
            right_eye = landmarks[5]  # Right eye landmark
            
            distance = math.sqrt(
                (left_eye.x - right_eye.x) ** 2 +
                (left_eye.y - right_eye.y) ** 2
            )
            return distance
        return 0
    except Exception as e:
        print(f"Error calculating eye distance: {e}")
        return 0

def is_eye_strain(distance):
    """Determine if eyes show signs of strain"""
    return distance < 0.05  # Threshold value
