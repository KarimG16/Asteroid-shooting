"""
Power-up classes
"""

import pygame
import random
from constants import *


class PowerUp:
    def __init__(self, x, y, type_name):
        self.x = x
        self.y = y
        self.size = POWERUP_SIZE
        self.type = type_name
        self.active = True
        
        # Set color based on type
        if self.type == "health":
            self.color = GREEN
            self.symbol = "+"
        elif self.type == "rapid_fire":
            self.color = YELLOW
            self.symbol = "R"
        elif self.type == "shield":
            self.color = CYAN
            self.symbol = "S"
    
    def draw(self, screen):
        """Draw power-up with pulsing effect"""
        pulse = int(5 * abs(pygame.time.get_ticks() % 1000 - 500) / 500)
        
        # Draw outer glow
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), 
                         self.size + pulse, 2)
        
        # Draw power-up
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)
        
        # Draw symbol
        font = pygame.font.Font(None, 24)
        text = font.render(self.symbol, True, BLACK)
        text_rect = text.get_rect(center=(int(self.x), int(self.y)))
        screen.blit(text, text_rect)
    
    def get_rect(self):
        """Get collision rectangle"""
        return pygame.Rect(self.x - self.size, self.y - self.size,
                          self.size * 2, self.size * 2)
    
    @staticmethod
    def spawn_random(enemies):
        """Spawn a random power-up, avoiding enemies"""
        for _ in range(10):  # Try 10 times to find a good spot
            x = random.randint(50, SCREEN_WIDTH - 50)
            y = random.randint(50, SCREEN_HEIGHT - 50)
            
            # Check if too close to enemies
            too_close = False
            for enemy in enemies:
                dist = ((x - enemy.x)**2 + (y - enemy.y)**2) ** 0.5
                if dist < 100:
                    too_close = True
                    break
            
            if not too_close:
                powerup_type = random.choice(["health", "rapid_fire", "shield"])
                return PowerUp(x, y, powerup_type)
        
        # If can't find good spot, just spawn anyway
        x = random.randint(50, SCREEN_WIDTH - 50)
        y = random.randint(50, SCREEN_HEIGHT - 50)
        powerup_type = random.choice(["health", "rapid_fire", "shield"])
        return PowerUp(x, y, powerup_type)
