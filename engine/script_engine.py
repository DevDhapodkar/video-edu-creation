import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

load_dotenv()

class ScriptEngine:
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def generate_script(self, topic: str, genre: str, duration: int, orientation: str):
        prompt = f"""
        Create a high-quality video script for a {genre} video about "{topic}".
        Duration: {duration} seconds.
        Orientation: {orientation}.
        
        The video should look professional and NOT like stock footage. 
        Each scene should have a narrator text and a detailed visual prompt for an AI image generator.
        The visual style should be consistent: "Hyper-realistic cinematic 3D render, studio lighting, detailed textures, professional color grading".
        
        Output the script in the following JSON format ONLY:
        {{
            "title": "Video Title",
            "scenes": [
                {{
                    "text": "Narrator speech text",
                    "image_prompt": "Detailed visual description for AI image generation, in the style mentioned",
                    "duration": 5
                }}
            ]
        }}
        Ensure the sum of scene durations matches roughly {duration} seconds.
        """
        
        response = self.model.generate_content(prompt)
        # Clean the response to ensure it's valid JSON
        content = response.text.strip()
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        
        return json.loads(content)

if __name__ == "__main__":
    # Test
    # engine = ScriptEngine(os.getenv("GEMINI_API_KEY"))
    # print(engine.generate_script("The formation of stars", "educational", 30, "portrait"))
    pass
