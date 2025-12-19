import json
import uuid
from datetime import datetime
import os

class MemoryBank:
    def __init__(self, storage_file='memory.json'):
        self.storage_file = storage_file
        self.memory = self._load()

    def _load(self):
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r') as f:
                    return json.load(f)
            except:
                return {"users": {}}
        return {"users": {}}

    def _save(self):
        with open(self.storage_file, 'w') as f:
            json.dump(self.memory, f, indent=2)

    def get_user_context(self, user_id):
        if user_id not in self.memory["users"]:
            self.memory["users"][user_id] = {
                "goals": [],
                "preferences": {},
                "history": []
            }
        return self.memory["users"][user_id]

    def add_interaction(self, user_id, message, sender):
        context = self.get_user_context(user_id)
        context["history"].append({
            "timestamp": datetime.now().isoformat(),
            "sender": sender,
            "message": message
        })
        self._save()

    def set_goal(self, user_id, goal):
        context = self.get_user_context(user_id)
        context["goals"].append({
            "id": str(uuid.uuid4()),
            "description": goal,
            "status": "active",
            "created_at": datetime.now().isoformat()
        })
        self._save()

    def get_active_goals(self, user_id):
        return [g for g in self.get_user_context(user_id)["goals"] if g["status"] == "active"]
