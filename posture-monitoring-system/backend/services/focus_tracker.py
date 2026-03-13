from datetime import datetime, timedelta

class FocusTracker:
    def __init__(self):
        self.focus_time = 0
        self.breaks_taken = 0
        self.posture_quality = 0.0

    def get_progress(self):
        """Get user progress data"""
        return {
            'focus_time': self.focus_time,
            'breaks_taken': self.breaks_taken,
            'posture_quality': self.posture_quality,
            'daily_scores': self._get_daily_scores()
        }

    def get_daily_summary(self):
        """Get daily summary"""
        return {
            'date': datetime.now().strftime('%Y-%m-%d'),
            'total_focus_time': self.focus_time,
            'break_count': self.breaks_taken,
            'average_posture': self.posture_quality,
            'alerts': 0
        }

    def _get_daily_scores(self):
        """Get scores for the past 7 days"""
        scores = []
        for i in range(7):
            date = (datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d')
            scores.append({
                'date': date,
                'score': 85 + (i * 5) % 15  # Sample data
            })
        return scores[::-1]

tracker = FocusTracker()

def get_progress():
    return tracker.get_progress()

def get_daily_summary():
    return tracker.get_daily_summary()
