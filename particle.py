"""
Particle effects for explosions and impacts
"""

import pygame
import random
import math
from constants import *


class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.size = random.randint(2, 6)
        self.lifetime = random.randint(20, 40)
        self.age = 0
        
        # Random velocity
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(1, 5)
        self.dx = speed * math.cos(angle)
        self.dy = speed * math.sin(angle)
        
        self.active = True
    
    def update(self):
        """Update particle"""
        self.x += self.dx
        self.y += self.dy
        self.dy += 0.2  # Gravity
        self.age += 1
        
        if self.age >= self.lifetime:
            self.active = False
    
    def draw(self, screen):
        """Draw particle with fading"""
        alpha = 1 - (self.age / self.lifetime)
        size = int(self.size * alpha)
        if size > 0:
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), size)


def create_explosion(x, y, color, count=20):
    """Create explosion particles"""
    particles = []
    for _ in range(count):
        particles.append(Particle(x, y, color))
    return particles
