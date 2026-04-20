import google.generativeai as genai
import json
import os
import urllib.parse
import requests
from dotenv import load_dotenv

load_dotenv()

class ScriptEngine:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.models_to_try = ['gemini-2.0-flash', 'gemini-1.5-flash', 'gemini-pro', 'gemini-flash-latest']
        self.model = None

    def generate_script(self, topic: str, genre: str, duration: int, orientation: str):
        last_error = None
        for model_name in self.models_to_try:
            try:
                print(f"Trying model: {model_name}")
                model = genai.GenerativeModel(model_name)
                prompt = f"""
                Create a high-end educational infographic video script about "{topic}".
                Duration: {duration} seconds.
                Orientation: {orientation}.
                
                For each scene, provide:
                1. Narrator Text
                2. Slide Title (short, punchy)
                3. 3-4 Key Bullet Points
                4. Background Mood (e.g., 'Deep Space', 'Ocean Blue', 'Modern Tech')
                
                Output the script in the following JSON format ONLY:
                {{
                    "title": "Video Title",
                    "scenes": [
                        {{
                            "text": "Narrator speech text",
                            "slide_title": "TITLE HERE",
                            "bullet_points": ["Point 1", "Point 2", "Point 3"],
                            "mood": "Deep Space",
                            "duration": 5
                        }}
                    ]
                }}
                Ensure the sum of scene durations matches roughly {duration} seconds.
                """
                
                response = model.generate_content(prompt)
                if not response or not hasattr(response, 'text'):
                    continue
                content = response.text.strip()
                if not content:
                    continue
                break # Success!
            except Exception as e:
                print(f"Model {model_name} failed: {e}")
                last_error = e
                continue
        else:
            # Final fallback: Pollinations.ai (100% Free, no key)
            try:
                print("Gemini failed or quota hit. Falling back to Pollinations.ai (Free Text API)...")
                response = requests.get(f"https://text.pollinations.ai/{urllib.parse.quote(prompt)}")
                if response.status_code == 200:
                    content = response.text.strip()
                else:
                    raise last_error
            except Exception as pe:
                print(f"Pollinations fallback failed: {pe}")
                raise last_error
        
        # At this point, 'content' should be populated from either Gemini or Pollinations
        
        # Remove markdown code blocks if present
        if "```" in content:
            # Find the first { and last } to extract JSON
            try:
                start = content.find("{")
                end = content.rfind("}") + 1
                content = content[start:end]
            except:
                if "```json" in content:
                    content = content.split("```json")[1].split("```")[0].strip()
                else:
                    content = content.split("```")[1].split("```")[0].strip()
        
        try:
            return json.loads(content)
        except json.JSONDecodeError as e:
            print(f"JSON Decode Error: {e}")
            print(f"Content: {content}")
            raise e

if __name__ == "__main__":
    # Test
    # engine = ScriptEngine(os.getenv("GEMINI_API_KEY"))
    # print(engine.generate_script("The formation of stars", "educational", 30, "portrait"))
    pass
