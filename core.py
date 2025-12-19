import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class BaseAgent:
    def __init__(self, name, tools=None):
        self.name = name
        self.tools = tools if tools else []
        self.api_key = os.getenv("gemini_api_key")
        
        if self.api_key:
            genai.configure(api_key=self.api_key)
            # List of models to try in order of preference/quota availability
            self.model_candidates = [
                'gemini-flash-latest',       # 1.5 Flash (Most stable/generous quota)
                'gemini-2.0-flash',          # 2.0 Flash (Preview, tighter limits)
                'gemini-pro',                # 1.0 Pro
                'gemini-2.0-flash-lite-preview-02-05'
            ]
            self.model = genai.GenerativeModel(self.model_candidates[0])
        else:
            self.model = None
            print("WARNING: No API Key found.")

    def generate_response(self, system_instruction, user_prompt, response_mime_type="text/plain"):
        if not self.model:
            return "Error: API Key missing."
            
        full_prompt = f"System: {system_instruction}\nUser: {user_prompt}"
        generation_config = genai.GenerationConfig(response_mime_type=response_mime_type)

        # Try generating with fallback candidates if 429 occurs
        errors = []
        for model_name in self.model_candidates:
            try:
                active_model = genai.GenerativeModel(model_name)
                response = active_model.generate_content(
                    full_prompt,
                    generation_config=generation_config
                )
                return response.text
            except Exception as e:
                errors.append(f"{model_name}: {str(e)}")
                if "429" in str(e) or "404" in str(e):
                    continue # Try next model
                else:
                    return f"Error: {str(e)}" # Stop on other errors
        
        return f"All models failed. Details: {'; '.join(errors)}"



    def run(self, prompt, context=None):
        raise NotImplementedError("Subclasses must implement run")
