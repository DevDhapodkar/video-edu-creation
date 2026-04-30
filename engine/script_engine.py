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
                Create a high-impact educational motion graphics script about "{topic}".
                Duration: {duration} seconds.
                Orientation: {orientation}.
                
                CRITICAL INSTRUCTION: The 'Narrator Text' MUST explicitly mention and explain the 'Bullet Points'. 
                The narration should be perfectly synced with what is shown visually.
                
                For each scene, you MUST provide:
                1. Narrator Text: A short, punchy script that EXPLAINS the 3 bullet points.
                2. Slide Title: A 2-3 word high-impact title (all caps).
                3. Bullet Points: Exactly 3 high-value points.
                4. Mood: One of 'Deep Space', 'Ocean Blue', 'Modern Tech', 'Nature Green', 'Sunset Orange'.
                5. Graphic Type: One of 'Flowchart', 'Grid', 'Particles', 'Graph'.
                
                Output the script in the following JSON format ONLY. 
                YOU MUST INCLUDE THE YOUTUBE METADATA FIELDS (title, description, tags, thumbnail_prompt) AT THE TOP LEVEL.
                
                {{
                    "title": "A catchy, viral-style video title",
                    "description": "A detailed, SEO-optimized YouTube description with keywords",
                    "tags": ["keyword1", "keyword2", "keyword3", "educational", "motion graphics"],
                    "thumbnail_prompt": "A cinematic, hyper-realistic photography prompt for a high-impact YouTube thumbnail background",
                    "scenes": [
                        {{
                            "text": "The narrator explains point A, B, and C here...",
                            "slide_title": "TITLE HERE",
                            "bullet_points": ["Point A", "Point B", "Point C"],
                            "mood": "Modern Tech",
                            "graphic_type": "Flowchart",
                            "duration": 6
                        }}
                    ]
                }}
                Ensure the total duration is roughly {duration} seconds.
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
