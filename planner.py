from .core import BaseAgent
from .tools import CalendarTool, ResourceSearchTool
import json
import datetime

class PlannerAgent(BaseAgent):
    def __init__(self):
        super().__init__("Planner", tools=[CalendarTool(), ResourceSearchTool()])

    def run(self, user_goal, user_context=None):
        cal = CalendarTool()
        start_date = cal.get_current_date()
        
        # System instruction to force JSON output
        system_instruction = (
            f"You are an expert study planner. Your goal is to create a 2-week study schedule for: '{user_goal}'. "
            f"Start date: {start_date}. "
            "Output ONLY valid JSON matching this schema: "
            "{ 'title': 'Plan Title', 'start_date': 'YYYY-MM-DD', 'modules': [ {'week': 1, 'topic': 'Main Topic', 'resources': ['URL/Book']}, ... ], 'note': 'Brief encouraging note.' }"
            "Do not include markdown or backticks."
        )

        user_prompt = f"Create a detailed plan for: {user_goal}"
        
        response_text = self.generate_response(system_instruction, user_prompt, response_mime_type="application/json")
        
        try:
            # Clean up if the model adds markdown
            cleaned_text = response_text.replace("```json", "").replace("```", "").strip()
            plan = json.loads(cleaned_text)
            return plan
        except json.JSONDecodeError:
             # Fallback if specific formatting fails
            return {
                "title": f"Study Plan for {user_goal}",
                "start_date": start_date,
                "modules": [
                    {"week": 1, "topic": "Fundamentals (Auto-generated)", "resources": ["Check online guides"]},
                    {"week": 2, "topic": "Practice", "resources": ["Project work"]}
                ],
                "note": f"Could not parse perfect JSON, but here is a start. Raw: {response_text[:50]}..."
            }
