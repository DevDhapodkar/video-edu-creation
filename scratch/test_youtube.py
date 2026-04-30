import os
from engine.youtube_engine import YouTubeEngine

def test_youtube_init():
    print("Testing YouTubeEngine initialization...")
    try:
        # This should fail gracefully or prompt for login if client_secrets.json exists
        engine = YouTubeEngine(client_secrets_path='client_secrets.json')
        print("Initialization finished.")
    except Exception as e:
        print(f"Initialization failed as expected: {e}")

if __name__ == "__main__":
    test_youtube_init()
