import requests
import urllib.parse
import os

class VisualEngine:
    def __init__(self, base_url="https://image.pollinations.ai/prompt/"):
        self.base_url = base_url

    def fetch_image(self, prompt: str, width: int, height: int, seed: int = None):
        encoded_prompt = urllib.parse.quote(prompt)
        url = f"{self.base_url}{encoded_prompt}?width={width}&height={height}&nologo=true"
        if seed:
            url += f"&seed={seed}"
        
        response = requests.get(url)
        if response.status_code == 200:
            return response.content
        else:
            raise Exception(f"Failed to fetch image: {response.status_code}")

    def save_image(self, prompt: str, width: int, height: int, output_path: str, seed: int = None):
        content = self.fetch_image(prompt, width, height, seed)
        with open(output_path, "wb") as f:
            f.write(content)
        return output_path

if __name__ == "__main__":
    # Test
    # engine = VisualEngine()
    # engine.save_image("A futuristic city in space, high detail", 1080, 1920, "test.jpg")
    pass
