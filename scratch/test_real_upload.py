import os
from engine.youtube_engine import YouTubeEngine

def test_actual_upload():
    print("Testing REAL YouTube upload with existing token.pickle...")
    engine = YouTubeEngine()
    
    if not engine.youtube:
        print("FAILED: YouTube service not initialized. Check if token.pickle is valid.")
        return

    # Create a dummy tiny file
    dummy_file = "scratch/dummy_test.txt"
    with open(dummy_file, "w") as f:
        f.write("This is a test upload for automation verification.")

    print("Attempting to upload dummy file (as a private video)...")
    try:
        # We'll use a .txt file just to test the API call, 
        # though YouTube usually expects video formats.
        # If this fails with 'invalid format', it still proves the AUTH works!
        video_id = engine.upload_video(
            dummy_file,
            "Automation Test Connection",
            "Testing the automated upload pipeline.",
            ["test", "automation"],
            privacy_status="private"
        )
        if video_id:
            print(f"SUCCESS! Auth is working. Video ID: {video_id}")
            print("You can delete this test upload from your YouTube Studio.")
    except Exception as e:
        print(f"UPLOAD FAILED: {e}")

if __name__ == "__main__":
    test_actual_upload()
