import time
from datetime import datetime, timedelta

class SessionTimer:
    def __init__(self):
        self.start_time = None
        self.elapsed_time = 0
        self.is_running = False

    def start(self):
        """Start the timer"""
        if not self.is_running:
            self.start_time = time.time()
            self.is_running = True

    def stop(self):
        """Stop the timer"""
        if self.is_running:
            self.elapsed_time += time.time() - self.start_time
            self.is_running = False

    def get_elapsed_time(self):
        """Get elapsed time in seconds"""
        if self.is_running:
            return self.elapsed_time + (time.time() - self.start_time)
        return self.elapsed_time

    def reset(self):
        """Reset the timer"""
        self.start_time = None
        self.elapsed_time = 0
        self.is_running = False

    def get_formatted_time(self):
        """Get formatted elapsed time"""
        seconds = int(self.get_elapsed_time())
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
