import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math
import os

class CanvasEngine:
    def __init__(self, width=1080, height=1920):
        self.width = width
        self.height = height
        # Load a premium font
        try:
            self.font_path = "/System/Library/Fonts/Supplemental/Futura.ttc"
            self.title_font = ImageFont.truetype(self.font_path, 80)
            self.body_font = ImageFont.truetype(self.font_path, 50)
        except:
            self.title_font = ImageFont.load_default()
            self.body_font = ImageFont.load_default()

    def get_frame(self, t, scene_data, duration):
        """
        Generates a single frame (1080x1920) for time t.
        """
        # Create base canvas with deep blue tint
        img = Image.new('RGBA', (self.width, self.height), (5, 5, 10, 255)) 
        draw = ImageDraw.Draw(img)
        
        # 1. Procedural Background (Neon Grid + Parallax)
        self._draw_background(draw, t, scene_data.get('mood', 'Default'))
        
        # 2. Dynamic Graphics (Flowchart/Graph)
        g_type = scene_data.get('graphic_type', 'Grid')
        if g_type == 'Flowchart':
            self._draw_flowchart(draw, t, scene_data.get('bullet_points', []), duration)
        elif g_type == 'Graph':
            self._draw_graph(draw, t, scene_data.get('bullet_points', []), duration)
        
        # 3. Kinetic Typography (Title)
        self._draw_title(draw, t, scene_data.get('slide_title', 'CONCEPT'), duration)
        
        # 4. Animated Infographics (Bullets)
        # (Only show bullets if not in a complex graphic mode, or show alongside)
        if g_type not in ['Flowchart', 'Graph']:
            self._draw_bullets(draw, t, scene_data.get('bullet_points', []), duration)
        
        # 5. Procedural Avatar (Pulse Core)
        self._draw_avatar(draw, t, duration)
        
        # Final Post-Process: Glow Overlay
        # (Simulated by pasting a blurred copy)
        return np.array(img.convert('RGB'))

    def _draw_background(self, draw, t, mood):
        # Deep Parallax Grid
        grid_size = 120
        offset_y = (t * 80) % grid_size
        
        # Draw perspective lines (vanishing point at top center)
        vp_x, vp_y = self.width // 2, self.height // 3
        for i in range(-10, 11):
            x_end = self.width // 2 + (i * 200)
            draw.line([(vp_x, vp_y), (x_end, self.height)], fill=(40, 40, 100), width=2)
            
        # Horizontal lines (scrolling)
        for i in range(15):
            y = vp_y + (i * 100 + offset_y)
            if y > vp_y:
                alpha = int(255 * (y - vp_y) / (self.height - vp_y))
                draw.line([(0, y), (self.width, y)], fill=(40, 40, 100, alpha), width=1)

    def _draw_flowchart(self, draw, t, bullets, duration):
        # Draw a professional flowchart from top to bottom
        for i, bullet in enumerate(bullets):
            delay = 0.5 + (i * 0.8)
            if t < delay: continue
            
            progress = min(1.0, (t - delay) / 0.5)
            y_pos = 450 + (i * 250)
            x_pos = self.width // 2
            
            # Box
            w, h = 600 * progress, 120 * progress
            draw.rectangle([x_pos - w//2, y_pos - h//2, x_pos + w//2, y_pos + h//2], 
                         outline=(168, 85, 247), width=3)
            
            # Arrow
            if i > 0 and progress > 0.5:
                prev_y = 450 + ((i-1) * 250) + 60
                draw.line([(x_pos, prev_y), (x_pos, y_pos - 60)], fill="#a855f7", width=4)
            
            # Text
            if progress > 0.8:
                draw.text((x_pos - w//2 + 20, y_pos - 20), bullet[:25].upper(), font=self.body_font, fill="white")

    def _draw_graph(self, draw, t, bullets, duration):
        # Animated Bar Graph
        x_start = 200
        y_base = 1200
        for i in range(len(bullets)):
            delay = 1.0 + (i * 0.4)
            progress = max(0, min(1.0, (t - delay) / 1.0))
            
            height = (400 + (i * 100)) * progress
            x_pos = x_start + (i * 250)
            
            # Bar
            draw.rectangle([x_pos, y_base - height, x_pos + 150, y_base], fill="#a855f7")
            
            # Label
            if progress > 0.5:
                draw.text((x_pos, y_base + 20), f"PT {i+1}", font=self.body_font, fill="white")

    def _draw_title(self, draw, t, text, duration):
        # Text animation: Slide and Fade
        # Entry animation (0-1s)
        progress = min(1.0, t / 0.8)
        # Exponential easing
        ease = 1.0 - math.exp(-5 * progress)
        
        x_pos = 100
        y_pos = 150 + (1.0 - ease) * 100 # Slides up
        
        # Draw a decorative bar
        bar_w = 10 * ease
        draw.rectangle([x_pos - 30, y_pos, x_pos - 20, y_pos + 80], fill="#a855f7")
        
        draw.text((x_pos, y_pos), text.upper(), font=self.title_font, fill=(255, 255, 255))

    def _draw_bullets(self, draw, t, bullets, duration):
        for i, bullet in enumerate(bullets):
            # Delayed entry for each bullet
            delay = 0.5 + (i * 0.3)
            if t < delay: continue
            
            progress = min(1.0, (t - delay) / 0.6)
            ease = 1.0 - math.exp(-4 * progress)
            
            y_pos = 400 + (i * 180)
            x_pos = 120 + (1.0 - ease) * 50
            
            # Draw bullet line
            draw.line([(80, y_pos + 25), (80, y_pos + 25 + 50 * ease)], fill="#a855f7", width=6)
            
            # Text opacity simulated via color
            color_val = int(255 * ease)
            draw.text((x_pos, y_pos + 20), bullet.upper(), font=self.body_font, fill=(color_val, color_val, color_val))

    def _draw_avatar(self, draw, t, duration):
        # A procedural "Voice Circle" at the bottom right
        center_x = self.width - 200
        center_y = self.height - 200
        
        # Base glow
        radius = 80 + 10 * math.sin(t * 10)
        draw.ellipse([center_x - radius, center_y - radius, center_x + radius, center_y + radius], 
                     outline=(168, 85, 247), width=3)
        
        # Orbits
        for i in range(3):
            angle = t * (2 + i)
            orb_x = center_x + (radius + 30) * math.cos(angle)
            orb_y = center_y + (radius + 30) * math.sin(angle)
            draw.ellipse([orb_x - 5, orb_y - 5, orb_x + 5, orb_y + 5], fill="#a855f7")
