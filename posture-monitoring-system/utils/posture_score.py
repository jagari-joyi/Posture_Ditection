import math

def calculate_posture_score(landmarks):
    """Calculate posture quality score from 0-100"""
    try:
        if not landmarks:
            return 0

        # Calculate spine alignment
        shoulder_left = landmarks[11]
        shoulder_right = landmarks[12]
        hip_left = landmarks[23]
        hip_right = landmarks[24]

        # Check alignment
        spine_alignment = check_spine_alignment(
            shoulder_left, shoulder_right,
            hip_left, hip_right
        )

        # Check head position
        head_score = check_head_position(landmarks)

        # Combined score
        score = (spine_alignment + head_score) / 2
        return min(100, max(0, score))
    except Exception as e:
        print(f"Error calculating posture score: {e}")
        return 0

def check_spine_alignment(shoulder_left, shoulder_right, hip_left, hip_right):
    """Check spine alignment quality"""
    shoulder_level = abs(shoulder_left.y - shoulder_right.y)
    hip_level = abs(hip_left.y - hip_right.y)

    if shoulder_level < 0.05 and hip_level < 0.05:
        return 100
    elif shoulder_level < 0.1 and hip_level < 0.1:
        return 80
    else:
        return 60

def check_head_position(landmarks):
    """Check head position relative to shoulders"""
    nose = landmarks[0]
    shoulder_left = landmarks[11]
    shoulder_right = landmarks[12]

    shoulder_center_x = (shoulder_left.x + shoulder_right.x) / 2
    head_offset = abs(nose.x - shoulder_center_x)

    if head_offset < 0.05:
        return 100
    elif head_offset < 0.1:
        return 80
    else:
        return 60
