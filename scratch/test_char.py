import requests
import urllib.parse
import os

char_prompt = "professional anime sensei teacher, female, glasses, holding a pointer, friendly expression, clean lines, transparent background, white background for easy removal, high quality"
char_url = f"https://image.pollinations.ai/prompt/{urllib.parse.quote(char_prompt)}?width=1024&height=1024&seed=AetherSensei&model=flux"

print(f"Fetching from: {char_url}")
try:
    response = requests.get(char_url, timeout=30)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        with open("test_teacher.png", "wb") as f:
            f.write(response.content)
        print("Success! Saved to test_teacher.png")
    else:
        print(f"Error content: {response.text[:200]}")
except Exception as e:
    print(f"Exception: {e}")
