import requests
import urllib.parse
import os

class VisualEngine:
    def __init__(self, base_url="https://image.pollinations.ai/prompt/"):
        self.base_url = base_url

    def save_slide(self, title, bullets, mood, width, height, output_path, character_path=None):
        from PIL import Image, ImageDraw, ImageFont, ImageFilter
        import random
        
        # 1. Background Logic
        mood_colors = {
            "Deep Space": ((10, 10, 30), (30, 30, 60)),
            "Ocean Blue": ((0, 40, 80), (0, 80, 120)),
            "Modern Tech": ((20, 20, 25), (40, 45, 55)),
            "Nature Green": ((20, 50, 20), (40, 80, 40)),
            "Sunset Orange": ((80, 20, 0), (120, 60, 20))
        }
        colors = mood_colors.get(mood, ((20, 20, 20), (50, 50, 50)))
        
        # Create Gradient
        img = Image.new('RGB', (width, height), colors[0])
        draw = ImageDraw.Draw(img)
        
        for y in range(height):
            r = int(colors[0][0] + (colors[1][0] - colors[0][0]) * (y / height))
            g = int(colors[0][1] + (colors[1][1] - colors[0][1]) * (y / height))
            b = int(colors[0][2] + (colors[1][2] - colors[0][2]) * (y / height))
            draw.line([(0, y), (width, y)], fill=(r, g, b))

        # Add subtle shapes
        for _ in range(8):
            x, y = random.randint(0, width), random.randint(0, height)
            r = random.randint(50, 200)
            draw.ellipse([x-r, y-r, x+r, y+r], outline=(255, 255, 255, 15), width=1)

        # 2. Character Overlay (The "Teacher")
        if character_path and os.path.exists(character_path):
            char_img = Image.open(character_path).convert("RGBA")
            # Resize character to fit nicely in the corner
            char_w = int(width * 0.4)
            aspect = char_img.height / char_img.width
            char_h = int(char_w * aspect)
            char_img = char_img.resize((char_w, char_h), Image.LANCZOS)
            
            # Position character in bottom right
            img.paste(char_img, (width - char_w, height - char_h), char_img)

        # 3. Text Logic
        try:
            title_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Futura.ttc", 80)
            bullet_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Futura.ttc", 45)
        except:
            title_font = ImageFont.load_default()
            bullet_font = ImageFont.load_default()

        # Draw Title
        draw.text((width*0.1, height*0.1), title.upper(), font=title_font, fill="white")
        draw.line([(width*0.1, height*0.2), (width*0.4, height*0.2)], fill="#a855f7", width=10)

        # Draw Bullets
        for i, bullet in enumerate(bullets):
            y_pos = height*0.3 + (i * 110)
            draw.text((width*0.12, y_pos), f"• {bullet}", font=bullet_font, fill="#f8fafc")

        img.save(output_path)
        return output_path


if __name__ == "__main__":
    # Test
    # engine = VisualEngine()
    # engine.save_image("A futuristic city in space, high detail", 1080, 1920, "test.jpg")
    pass
