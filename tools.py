from datetime import datetime, timedelta

class CalendarTool:
    def get_current_date(self):
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def schedule_event(self, title, start_time, duration_hours):
        # In a real app, this would connect to Google Calendar
        return {
            "status": "success",
            "message": f"Scheduled '{title}' at {start_time} for {duration_hours} hours."
        }

class ResourceSearchTool:
    def search(self, query):
        # Mocking a search for study materials
        return [
            f"Introduction to {query}",
            f"Advanced {query} Concepts",
            f"Practice Exercises for {query}"
        ]
