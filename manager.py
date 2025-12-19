from .core import BaseAgent
from .planner import PlannerAgent
from .memory import MemoryBank

class ManagerAgent(BaseAgent):
    def __init__(self, memory: MemoryBank):
        super().__init__("Manager")
        self.memory = memory
        self.planner = PlannerAgent()

    def process_request(self, user_id, user_message):
        self.memory.add_interaction(user_id, user_message, "user")
        
        # 1. Use LLM to decide intent (Plan vs Chat)
        # Using a simple heuristic + LLM for chat to save latency on classification, 
        # or we could ask LLM "Is this a request for a plan? Yes/No"
        
        # For this 'interactive' requested version, let's treat "plan", "learn", "study" as triggers
        is_plan_request = any(word in user_message.lower() for word in ["plan", "schedule", "roadmap", "learn"])
        
        response_data = {}
        
        if is_plan_request:
            self.memory.set_goal(user_id, user_message)
            plan = self.planner.run(user_message)
            response_data = {
                "type": "plan",
                "content": plan,
                "text": plan.get("note", "Here is your plan!")
            }
        else:
            # Interactive Chat
            history = self.memory.get_user_context(user_id).get("history", [])
            # Format last few messages for context
            context_str = "\n".join([f"{msg['sender']}: {msg['message']}" for msg in history[-5:]])
            
            system_instruction = (
                "You are 'Aspire', a friendly and motivational study concierge. "
                "Keep responses concise (max 2-3 sentences) and encouraging. "
                "If the user asks for a plan, tell them to say 'Help me learn X'."
            )
            
            response_text = self.generate_response(system_instruction, context_str + f"\nuser: {user_message}")
            
            response_data = {
                "type": "chat",
                "text": response_text
            }
            
        self.memory.add_interaction(user_id, response_data["text"], "agent")
        return response_data
