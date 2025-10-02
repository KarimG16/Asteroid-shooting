"""
Asset manager for loading and caching game images
"""

import pygame
import os


class AssetsManager:
    """Manages game assets (images, sprites, etc.)"""
    
    def __init__(self):
        self.assets = {}
        self.assets_dir = "assets"
        self.load_all_assets()
    
    def load_all_assets(self):
        """Load all game assets"""
        # Try to load Su-57 fighter jet
        self.assets['su57'] = self.load_image('su57.png', (64, 64))
        
        # Try to load angry asteroid
        self.assets['asteroid_angry'] = self.load_image('asteroid_angry.png', (40, 40))
        
        # Try to load Thorned boss
        self.assets['boss_thorned'] = self.load_image('boss_thorned.png', (160, 160))
        
        # If assets don't exist, create procedural ones
        if self.assets['su57'] is None:
            self.assets['su57'] = self.create_su57_sprite()
        
        if self.assets['asteroid_angry'] is None:
            self.assets['asteroid_angry'] = self.create_angry_asteroid()
        
        if self.assets['boss_thorned'] is None:
            self.assets['boss_thorned'] = self.create_thorned_boss()
    
    def load_image(self, filename, size=None):
        """Load an image from assets folder"""
        filepath = os.path.join(self.assets_dir, filename)
        
        if not os.path.exists(filepath):
            return None
        
        try:
            image = pygame.image.load(filepath).convert_alpha()
            if size:
                image = pygame.transform.scale(image, size)
            return image
        except Exception as e:
            print(f"Failed to load {filename}: {e}")
            return None
    
    def create_su57_sprite(self):
        """Create procedural Su-57 fighter jet sprite"""
        size = 64
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # Fighter jet body (sleek and angular)
        body_color = (100, 100, 120)  # Gray metallic
        accent_color = (150, 150, 180)
        dark_color = (60, 60, 80)
        
        # Main fuselage
        pygame.draw.polygon(surface, body_color, [
            (size//2, 5),  # Nose
            (size//2 - 8, size//2),  # Left mid
            (size//2 - 6, size - 5),  # Left tail
            (size//2 + 6, size - 5),  # Right tail
            (size//2 + 8, size//2),  # Right mid
        ])
        
        # Wings (swept back)
        pygame.draw.polygon(surface, accent_color, [
            (size//2 - 8, size//2),
            (5, size//2 + 15),
            (10, size//2 + 10),
        ])
        pygame.draw.polygon(surface, accent_color, [
            (size//2 + 8, size//2),
            (size - 5, size//2 + 15),
            (size - 10, size//2 + 10),
        ])
        
        # Canopy (cockpit)
        pygame.draw.circle(surface, (100, 200, 255), (size//2, 15), 4)
        
        # Engine exhaust glow
        pygame.draw.circle(surface, (255, 100, 50), (size//2 - 4, size - 6), 3)
        pygame.draw.circle(surface, (255, 100, 50), (size//2 + 4, size - 6), 3)
        
        # Details
        pygame.draw.line(surface, dark_color, (size//2, 5), (size//2, size - 5), 2)
        
        return surface
    
    def create_angry_asteroid(self):
        """Create procedural angry asteroid sprite"""
        size = 40
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # Rocky body
        rock_color = (120, 80, 60)
        pygame.draw.circle(surface, rock_color, (size//2, size//2), size//2 - 2)
        
        # Add jagged edges
        import random
        random.seed(42)  # Consistent look
        for i in range(8):
            angle = (i / 8) * 6.28
            x = size//2 + int((size//2 - 4) * pygame.math.Vector2(1, 0).rotate_rad(angle).x)
            y = size//2 + int((size//2 - 4) * pygame.math.Vector2(1, 0).rotate_rad(angle).y)
            pygame.draw.circle(surface, rock_color, (x, y), 4)
        
        # Angry face
        # Eyes (angry slant)
        eye_color = (255, 50, 50)
        pygame.draw.line(surface, eye_color, (12, 14), (16, 16), 3)
        pygame.draw.line(surface, eye_color, (24, 16), (28, 14), 3)
        
        # Angry mouth
        mouth_points = [(12, 28), (size//2, 24), (28, 28)]
        pygame.draw.lines(surface, eye_color, False, mouth_points, 3)
        
        # Eyebrows (angry)
        pygame.draw.line(surface, eye_color, (10, 12), (17, 14), 2)
        pygame.draw.line(surface, eye_color, (23, 14), (30, 12), 2)
        
        return surface
    
    def create_thorned_boss(self):
        """Create procedural thorned boss sprite (Geometry Dash style)"""
        size = 160
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        # Main sphere
        center = size // 2
        radius = size // 2 - 20
        
        # Dark core
        pygame.draw.circle(surface, (80, 0, 80), (center, center), radius)
        pygame.draw.circle(surface, (150, 0, 150), (center, center), radius, 5)
        
        # Add thorns/spikes around the sphere
        num_spikes = 16
        for i in range(num_spikes):
            angle = (i / num_spikes) * 6.28
            
            # Base of spike
            base_x = center + int(radius * pygame.math.Vector2(1, 0).rotate_rad(angle).x)
            base_y = center + int(radius * pygame.math.Vector2(1, 0).rotate_rad(angle).y)
            
            # Tip of spike
            spike_length = 25
            tip_x = center + int((radius + spike_length) * pygame.math.Vector2(1, 0).rotate_rad(angle).x)
            tip_y = center + int((radius + spike_length) * pygame.math.Vector2(1, 0).rotate_rad(angle).y)
            
            # Draw spike triangle
            offset = 0.15
            left_x = center + int((radius - 5) * pygame.math.Vector2(1, 0).rotate_rad(angle - offset).x)
            left_y = center + int((radius - 5) * pygame.math.Vector2(1, 0).rotate_rad(angle - offset).y)
            right_x = center + int((radius - 5) * pygame.math.Vector2(1, 0).rotate_rad(angle + offset).x)
            right_y = center + int((radius - 5) * pygame.math.Vector2(1, 0).rotate_rad(angle + offset).y)
            
            pygame.draw.polygon(surface, (200, 0, 200), [
                (tip_x, tip_y),
                (left_x, left_y),
                (right_x, right_y)
            ])
            pygame.draw.polygon(surface, (255, 100, 255), [
                (tip_x, tip_y),
                (left_x, left_y),
                (right_x, right_y)
            ], 2)
        
        # Add angry face
        # Eyes
        eye_offset = 20
        pygame.draw.circle(surface, (255, 0, 0), (center - eye_offset, center - 10), 8)
        pygame.draw.circle(surface, (255, 0, 0), (center + eye_offset, center - 10), 8)
        pygame.draw.circle(surface, (50, 0, 0), (center - eye_offset, center - 10), 4)
        pygame.draw.circle(surface, (50, 0, 0), (center + eye_offset, center - 10), 4)
        
        # Evil grin
        pygame.draw.arc(surface, (255, 0, 0), 
                       (center - 30, center + 5, 60, 30), 
                       3.14, 0, 4)
        
        return surface
    
    def get_asset(self, name):
        """Get an asset by name"""
        return self.assets.get(name)
    
    def get_rotated_asset(self, name, angle):
        """Get a rotated version of an asset"""
        asset = self.get_asset(name)
        if asset:
            return pygame.transform.rotate(asset, -angle)  # Negative because pygame rotates counter-clockwise
        return None

