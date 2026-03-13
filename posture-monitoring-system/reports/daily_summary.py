from datetime import datetime
import json

class DailySummaryGenerator:
    def __init__(self):
        self.summary_data = {
            'date': datetime.now().strftime('%Y-%m-%d'),
            'total_focus_time': 0,
            'break_count': 0,
            'average_posture_score': 0,
            'alerts_triggered': 0,
            'peak_focus_time': '',
            'suggestions': []
        }

    def generate_summary(self, session_data):
        """Generate daily summary from session data"""
        self.summary_data['total_focus_time'] = self._calculate_total_focus(session_data)
        self.summary_data['break_count'] = self._count_breaks(session_data)
        self.summary_data['average_posture_score'] = self._calculate_avg_posture(session_data)
        self.summary_data['alerts_triggered'] = self._count_alerts(session_data)
        self.summary_data['suggestions'] = self._generate_suggestions()
        return self.summary_data

    def _calculate_total_focus(self, data):
        """Calculate total focus time"""
        return sum(session.get('duration', 0) for session in data)

    def _count_breaks(self, data):
        """Count breaks taken"""
        return len([s for s in data if s.get('is_break', False)])

    def _calculate_avg_posture(self, data):
        """Calculate average posture score"""
        scores = [s.get('posture_score', 0) for s in data]
        return sum(scores) / len(scores) if scores else 0

    def _count_alerts(self, data):
        """Count alerts triggered"""
        return len([s for s in data if s.get('alert', False)])

    def _generate_suggestions(self):
        """Generate improvement suggestions"""
        suggestions = []
        if self.summary_data['average_posture_score'] < 70:
            suggestions.append('Try to maintain better posture alignment')
        if self.summary_data['break_count'] < 3:
            suggestions.append('Take more frequent breaks')
        if self.summary_data['alerts_triggered'] > 5:
            suggestions.append('Work on reducing bad posture habits')
        return suggestions

    def save_summary(self, filename):
        """Save summary to JSON file"""
        with open(filename, 'w') as f:
            json.dump(self.summary_data, f, indent=2)

generator = DailySummaryGenerator()
