from moviepy import vfx, ImageClip
import numpy as np

print(f"vfx: {vfx}")
print(f"vfx.CrossFadeIn: {getattr(vfx, 'CrossFadeIn', 'Not Found')}")

# Try to create a clip and apply effect
clip = ImageClip(np.zeros((100, 100, 3)), duration=2)
try:
    # Method 1: with_effects
    # In MoviePy 2.x, CrossFadeIn is a class in moviepy.video.fx
    if hasattr(vfx, 'CrossFadeIn'):
        new_clip = clip.with_effects([vfx.CrossFadeIn(0.5)])
        print("Method 1 (with_effects) success")
except Exception as e:
    print(f"Method 1 failed: {e}")

try:
    # Method 2: new syntax
    new_clip = clip.effects.crossfadein(0.5)
    print("Method 2 (clip.effects.crossfadein) success")
except Exception as e:
    print(f"Method 2 failed: {e}")
