"""
Bullet class for player and enemy projectiles
"""

import pygame
import math
from constants import *


class Bullet:
    def __init__(self, x, y, angle, is_player=True):
        self.x = x
        self.y = y
        self.angle = angle
        self.speed = BULLET_SPEED
        self.size = BULLET_SIZE
        self.is_player = is_player
        self.damage = BULLET_DAMAGE
        self.active = True
        
        # Calculate velocity
        self.dx = self.speed * math.cos(angle)
        self.dy = self.speed * math.sin(angle)
    
    def update(self):
        """Update bullet position"""
        self.x += self.dx
        self.y += self.dy
        
        # Deactivate if off screen
        if (self.x < 0 or self.x > SCREEN_WIDTH or 
            self.y < 0 or self.y > SCREEN_HEIGHT):
            self.active = False
    
    def draw(self, screen):
        """Draw bullet"""
        color = YELLOW if self.is_player else RED
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), self.size)
    
    def get_rect(self):
        """Get collision rectangle"""
        return pygame.Rect(self.x - self.size, self.y - self.size, 
                          self.size * 2, self.size * 2)
