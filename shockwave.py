"""
Shockwave effects from explosions
"""

import pygame
import math
from constants import *


class Shockwave:
    def __init__(self, x, y, max_radius=300):
        self.x = x
        self.y = y
        self.radius = 0
        self.max_radius = max_radius
        self.expansion_speed = 500  # pixels per second
        self.active = True
        self.affected_enemies = set()  # Track which enemies have been slowed
        self.player_affected = False
        
    def update(self, dt):
        """Expand the shockwave"""
        self.radius += self.expansion_speed * dt
        
        if self.radius >= self.max_radius:
            self.active = False
    
    def draw(self, screen):
        """Draw expanding shockwave ring"""
        if self.radius > 0:
            # Multiple ring layers for effect
            for i in range(3):
                ring_radius = self.radius - (i * 10)
                if ring_radius > 0:
                    alpha = int(200 * (1 - self.radius / self.max_radius))
                    
                    # Create surface for transparent ring
                    ring_surface = pygame.Surface((ring_radius * 2, ring_radius * 2), pygame.SRCALPHA)
                    
                    # Draw ring with decreasing alpha
                    color = (255, 200, 100, max(0, alpha - i * 50))
                    pygame.draw.circle(ring_surface, color, (ring_radius, ring_radius), 
                                     ring_radius, max(2, 8 - i * 2))
                    
                    screen.blit(ring_surface, 
                              (self.x - ring_radius, self.y - ring_radius))
    
    def check_entity_hit(self, entity_x, entity_y, entity_id=None):
        """Check if entity is within shockwave radius"""
        distance = math.sqrt((entity_x - self.x)**2 + (entity_y - self.y)**2)
        
        # Check if entity is within the expanding ring
        ring_thickness = 50
        if abs(distance - self.radius) < ring_thickness:
            # Make sure we only affect each entity once
            if entity_id is not None and entity_id not in self.affected_enemies:
                self.affected_enemies.add(entity_id)
                return True
            elif entity_id is None and not self.player_affected:
                self.player_affected = True
                return True
        
        return False
