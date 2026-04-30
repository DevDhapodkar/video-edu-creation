import os
import requests
import urllib.parse
from PIL import Image, ImageDraw, ImageFont
import numpy as np

class VisualEngine:
    def __init__(self, base_url="https://image.pollinations.ai/prompt/"):
        self.base_url = base_url

    def create_background(self, mood, width, height, output_path):
        # AI Image Prompts based on mood - Professional Documentary Style
        mood_prompts = {
            "Deep Space": "cinematic hyper-realistic space telescope photography, nebula, 8k resolution, documentary style, IMAX",
            "Ocean Blue": "breathtaking aerial shot of deep blue ocean waves, cinematic lighting, 8k, professional nature documentary",
            "Modern Tech": "clean minimalist laboratory, futuristic server room, blue neon accents, professional architectural photography, 8k",
            "Nature Green": "lush rainforest canopy, morning mist, cinematic lighting, national geographic style, 8k",
            "Sunset Orange": "dramatic golden hour over mountain peaks, silhouette, professional landscape photography, 8k"
        }
        
        prompt = mood_prompts.get(mood, f"{mood} background, cinematic, digital art, high detail, 4k")
        encoded_prompt = urllib.parse.quote(prompt)
        url = f"{self.base_url}{encoded_prompt}?width={width}&height={height}&seed={os.urandom(4).hex()}&model=flux"
        
        try:
            print(f"  [VisualEngine] Fetching AI background for mood '{mood}'...")
            response = requests.get(url, timeout=20)
            if response.status_code == 200:
                with open(output_path, "wb") as f:
                    f.write(response.content)
                print(f"  [VisualEngine] AI background saved to {output_path}")
                return output_path
        except Exception as e:
            print(f"  [VisualEngine] Failed to fetch AI background: {e}. Falling back to gradient.")

        # Fallback to gradient if AI fails
        mood_colors = {
            "Deep Space": ((10, 10, 30), (30, 30, 60)),
            "Ocean Blue": ((0, 40, 80), (0, 80, 120)),
            "Modern Tech": ((20, 20, 25), (40, 45, 55)),
            "Nature Green": ((20, 50, 20), (40, 80, 40)),
            "Sunset Orange": ((80, 20, 0), (120, 60, 20))
        }
        colors = mood_colors.get(mood, ((20, 20, 20), (50, 50, 50)))
        base = Image.new('RGB', (1, height), colors[0])
        for y in range(height):
            r = int(colors[0][0] + (colors[1][0] - colors[0][0]) * (y / height))
            g = int(colors[0][1] + (colors[1][1] - colors[0][1]) * (y / height))
            b = int(colors[0][2] + (colors[1][2] - colors[0][2]) * (y / height))
            base.putpixel((0, y), (r, g, b))
        img = base.resize((width, height), resample=Image.Resampling.BILINEAR)
        img.save(output_path, quality=90)
        return output_path

    def create_particles(self, width, height, duration, output_path):
        # Create a procedural particle overlay (floating dust/stars)
        from PIL import Image, ImageDraw
        import random
        
        frames = []
        num_particles = 40
        particles = [{"x": random.randint(0, width), "y": random.randint(0, height), "s": random.uniform(1, 4)} for _ in range(num_particles)]
        
        # We'll create a few frames and loop them or just create a slow drift
        fps = 12
        for f in range(int(duration * fps)):
            img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)
            for p in particles:
                p["y"] -= p["s"] * 1.5 # Drift up
                p["x"] += np.sin(f/10) * 0.5 # Slight sway
                if p["y"] < -10: p["y"] = height + 10
                
                # Draw particle with glow
                draw.ellipse([p["x"], p["y"], p["x"]+p["s"], p["y"]+p["s"]], fill=(255, 255, 255, 150))
            frames.append(np.array(img))
        
        # Save as a temporary clip (we'll actually just return the frames to VideoEngine)
        return frames

    def create_text_layer(self, title, bullets, width, height, output_path):
        img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        try:
            title_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Futura.ttc", 90)
            bullet_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Futura.ttc", 50)
        except:
            title_font = ImageFont.load_default()
            bullet_font = ImageFont.load_default()

        # Draw Title with Premium Typography (Serif + Sans Mix)
        title_text = title.upper()
        
        # Vignette Effect for focus
        vignette = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        v_draw = ImageDraw.Draw(vignette)
        for i in range(200):
            alpha = int(150 * (i / 200)**2)
            v_draw.rectangle([i, i, width-i, height-i], outline=(0, 0, 0, alpha))
        img.paste(vignette, (0, 0), vignette)

        # Draw Title with Accent Box
        title_w = draw.textbbox((0, 0), title_text, font=title_font)[2]
        box_padding = 40
        draw.rectangle([width*0.08, height*0.08, width*0.08 + title_w + box_padding*2, height*0.18], fill="#a855f7")
        draw.text((width*0.08 + box_padding, height*0.1), title_text, font=title_font, fill="white")

        # Draw Bullets with Minimalist Line Accents
        for i, bullet in enumerate(bullets):
            y_pos = height*0.3 + (i * 160)
            
            # Line accent
            draw.line([(width*0.08, y_pos), (width*0.08, y_pos+100)], fill="#a855f7", width=10)
            
            # Bullet text with high contrast
            draw.text((width*0.12, y_pos), bullet.upper(), font=bullet_font, fill="white")
            
            # Sub-text line
            draw.line([(width*0.12, y_pos+110), (width*0.4, y_pos+110)], fill=(255, 255, 255, 100), width=2)

        img.save(output_path)
        return output_path

    def create_thumbnail(self, title, thumbnail_prompt, width, height, output_path):
        """Creates a high-impact YouTube thumbnail."""
        print(f"  [VisualEngine] Creating thumbnail for: {title}")
        
        # 1. Fetch AI Background
        encoded_prompt = urllib.parse.quote(thumbnail_prompt + ", high contrast, cinematic, vibrant colors, 4k")
        url = f"{self.base_url}{encoded_prompt}?width={width}&height={height}&seed={os.urandom(4).hex()}&model=flux"
        
        try:
            response = requests.get(url, timeout=20)
            if response.status_code == 200:
                with open(output_path, "wb") as f:
                    f.write(response.content)
            else:
                self.create_background("Modern Tech", width, height, output_path)
        except:
            self.create_background("Modern Tech", width, height, output_path)

        # 2. Overlay Text
        img = Image.open(output_path).convert("RGBA")
        if img.size != (width, height):
            img = img.resize((width, height), Image.Resampling.LANCZOS)
        draw = ImageDraw.Draw(img)
        
        try:
            # Try to use a very bold font for thumbnail
            font_path = "/System/Library/Fonts/Supplemental/Futura.ttc"
            title_font = ImageFont.truetype(font_path, 120)
        except:
            title_font = ImageFont.load_default()

        # Add a dark gradient at the bottom for readability
        overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        o_draw = ImageDraw.Draw(overlay)
        for i in range(height // 2):
            alpha = int(200 * (i / (height // 2)))
            o_draw.line([(0, height-i), (width, height-i)], fill=(0, 0, 0, alpha))
        img = Image.alpha_composite(img, overlay)
        draw = ImageDraw.Draw(img)

        # Draw Title with Shadow
        text = title.upper()
        # Wrap text if too long
        words = text.split()
        lines = []
        current_line = []
        for word in words:
            current_line.append(word)
            w = draw.textbbox((0, 0), " ".join(current_line), font=title_font)[2]
            if w > width * 0.8:
                current_line.pop()
                lines.append(" ".join(current_line))
                current_line = [word]
        lines.append(" ".join(current_line))

        y_text = height - (len(lines) * 140) - 60
        for line in lines:
            w = draw.textbbox((0, 0), line, font=title_font)[2]
            # Shadow
            draw.text(((width - w) / 2 + 5, y_text + 5), line, font=title_font, fill="black")
            # Main Text
            draw.text(((width - w) / 2, y_text), line, font=title_font, fill="#facc15") # Gold/Yellow
            y_text += 140

        img.convert("RGB").save(output_path, quality=95)
        return output_path
