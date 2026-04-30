from moviepy import ImageClip
import numpy as np

clip = ImageClip(np.zeros((100, 100, 3)), duration=2)
try:
    print("Testing resized with lambda...")
    # This was valid in MoviePy 1.x
    new_clip = clip.resized(lambda t: 1 + 0.1 * t)
    print("Success!")
except Exception as e:
    print(f"Failed: {e}")
