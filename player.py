"""
Player character class
"""

import pygame
import math
from constants import *


# Global assets manager (will be set by game)
assets_manager = None

def set_assets_manager(manager):
    """Set the global assets manager"""
    global assets_manager
    assets_manager = manager


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = PLAYER_SIZE
        self.speed = PLAYER_SPEED
        self.base_speed = PLAYER_SPEED  # Store original speed
        self.health = PLAYER_MAX_HEALTH
        self.max_health = PLAYER_MAX_HEALTH
        self.angle = 0
        self.last_shot = 0
        self.fire_rate = PLAYER_FIRE_RATE
        
        # Invincibility frames (prevent multi-hit)
        self.invincible = False
        self.invincible_timer = 0
        self.invincible_duration = 1000  # 1 second of invincibility after hit
        
        # Slow effect from shockwave
        self.slowed = False
        self.slow_timer = 0
        self.slow_duration = 500  # 0.5 seconds in milliseconds
        self.slow_multiplier = 0.75  # 25% slow = 75% speed remaining
        
        # Power-ups
        self.rapid_fire = False
        self.rapid_fire_end = 0
        self.shield = False
        self.shield_end = 0
        
    def apply_slow(self):
        """Apply slow effect from shockwave"""
        self.slowed = True
        self.slow_timer = pygame.time.get_ticks()
        self.speed = self.base_speed * self.slow_multiplier
    
    def update(self, keys, mouse_pos, mouse_movement_mode=False):
        """Update player position and rotation"""
        # Update invincibility timer
        current_time = pygame.time.get_ticks()
        if self.invincible and current_time - self.invincible_timer > self.invincible_duration:
            self.invincible = False
        
        # Update slow effect
        if self.slowed:
            if current_time - self.slow_timer > self.slow_duration:
                self.slowed = False
                self.speed = self.base_speed
        
        # Movement
        dx = 0
        dy = 0
        
        if mouse_movement_mode:
            # Mouse-based movement (OPTIMIZED for touchpads!)
            # Move towards mouse position smoothly
            target_dx = mouse_pos[0] - self.x
            target_dy = mouse_pos[1] - self.y
            distance = math.sqrt(target_dx**2 + target_dy**2)
            
            # Larger dead zone for touchpad comfort (don't move if cursor is close)
            if distance > 50:  # Increased from 20 to 50 for better touchpad control
                # Smooth acceleration based on distance
                # Further away = faster movement (easier touchpad control)
                speed_multiplier = min(distance / 100, 2.0)  # Max 2x speed
                adjusted_speed = self.speed * (0.7 + 0.3 * speed_multiplier)
                
                # Normalize and apply speed
                dx = (target_dx / distance) * adjusted_speed
                dy = (target_dy / distance) * adjusted_speed
        else:
            # Keyboard movement (original)
            if keys[pygame.K_w] or keys[pygame.K_UP]:
                dy -= self.speed
            if keys[pygame.K_s] or keys[pygame.K_DOWN]:
                dy += self.speed
            if keys[pygame.K_a] or keys[pygame.K_LEFT]:
                dx -= self.speed
            if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
                dx += self.speed
            
            # Diagonal movement normalization
            if dx != 0 and dy != 0:
                dx *= 0.707
                dy *= 0.707
        
        # Update position with screen bounds
        self.x = max(self.size, min(SCREEN_WIDTH - self.size, self.x + dx))
        self.y = max(self.size, min(SCREEN_HEIGHT - self.size, self.y + dy))
        
        # Rotate towards mouse
        dx = mouse_pos[0] - self.x
        dy = mouse_pos[1] - self.y
        self.angle = math.atan2(dy, dx)
        
        # Update power-ups
        current_time = pygame.time.get_ticks()
        if self.rapid_fire and current_time > self.rapid_fire_end:
            self.rapid_fire = False
            self.fire_rate = PLAYER_FIRE_RATE
        
        if self.shield and current_time > self.shield_end:
            self.shield = False
    
    def shoot(self):
        """Check if player can shoot"""
        current_time = pygame.time.get_ticks()
        if current_time - self.last_shot > self.fire_rate:
            self.last_shot = current_time
            return True
        return False
    
    def take_damage(self, damage):
        """Take damage, returns True if dead"""
        # Can't take damage if shielded or invincible
        if self.shield or self.invincible:
            return False
        
        # Take damage
        self.health -= damage
        
        # Activate invincibility frames
        self.invincible = True
        self.invincible_timer = pygame.time.get_ticks()
        
        return self.health <= 0
    
    def heal(self, amount):
        """Heal player"""
        self.health = min(self.max_health, self.health + amount)
    
    def activate_rapid_fire(self):
        """Activate rapid fire power-up"""
        self.rapid_fire = True
        self.rapid_fire_end = pygame.time.get_ticks() + POWERUP_DURATION
        self.fire_rate = PLAYER_FIRE_RATE // 3
    
    def activate_shield(self):
        """Activate shield power-up"""
        self.shield = True
        self.shield_end = pygame.time.get_ticks() + POWERUP_DURATION
    
    def draw(self, screen):
        """Draw player as detailed spaceship"""
        # Flash when invincible (not shield)
        if self.invincible and not self.shield:
            flash = int(pygame.time.get_ticks() / 100) % 2
            if flash == 0:
                return  # Don't draw on some frames to create flashing effect
        
        length = self.size
        
        # Main body points (elongated triangle)
        nose = (
            self.x + length * math.cos(self.angle),
            self.y + length * math.sin(self.angle)
        )
        
        left_wing = (
            self.x + (length * 0.6) * math.cos(self.angle + 2.5),
            self.y + (length * 0.6) * math.sin(self.angle + 2.5)
        )
        
        right_wing = (
            self.x + (length * 0.6) * math.cos(self.angle - 2.5),
            self.y + (length * 0.6) * math.sin(self.angle - 2.5)
        )
        
        # Rear points (wider base)
        left_rear = (
            self.x + (length * 0.4) * math.cos(self.angle + 2.8),
            self.y + (length * 0.4) * math.sin(self.angle + 2.8)
        )
        
        right_rear = (
            self.x + (length * 0.4) * math.cos(self.angle - 2.8),
            self.y + (length * 0.4) * math.sin(self.angle - 2.8)
        )
        
        # Draw shield effect
        if self.shield:
            pygame.draw.circle(screen, CYAN, (int(self.x), int(self.y)), 
                             self.size + 8, 3)
            # Pulsing shield
            pulse = int(3 * abs(math.sin(pygame.time.get_ticks() * 0.01)))
            pygame.draw.circle(screen, CYAN, (int(self.x), int(self.y)), 
                             self.size + 5 + pulse, 1)
        
        # Choose color based on power-up status
        if self.rapid_fire:
            body_color = YELLOW
            accent_color = ORANGE
        else:
            body_color = (100, 180, 255)  # Light blue
            accent_color = (0, 100, 200)  # Dark blue
        
        # Draw engine glow (at the back)
        engine_left = (
            self.x + (length * 0.3) * math.cos(self.angle + math.pi + 0.5),
            self.y + (length * 0.3) * math.sin(self.angle + math.pi + 0.5)
        )
        engine_right = (
            self.x + (length * 0.3) * math.cos(self.angle + math.pi - 0.5),
            self.y + (length * 0.3) * math.sin(self.angle + math.pi - 0.5)
        )
        
        # Engine flames (animated)
        flame_length = 8 + int(3 * abs(math.sin(pygame.time.get_ticks() * 0.02)))
        pygame.draw.circle(screen, ORANGE, (int(engine_left[0]), int(engine_left[1])), 3)
        pygame.draw.circle(screen, YELLOW, (int(engine_left[0]), int(engine_left[1])), 2)
        pygame.draw.circle(screen, ORANGE, (int(engine_right[0]), int(engine_right[1])), 3)
        pygame.draw.circle(screen, YELLOW, (int(engine_right[0]), int(engine_right[1])), 2)
        
        # Draw main ship body (filled)
        main_body = [nose, right_wing, right_rear, left_rear, left_wing]
        pygame.draw.polygon(screen, body_color, main_body)
        
        # Draw ship outline
        pygame.draw.polygon(screen, WHITE, main_body, 2)
        
        # Draw cockpit (a bright spot near the front)
        cockpit_pos = (
            self.x + (length * 0.3) * math.cos(self.angle),
            self.y + (length * 0.3) * math.sin(self.angle)
        )
        pygame.draw.circle(screen, accent_color, (int(cockpit_pos[0]), int(cockpit_pos[1])), 4)
        pygame.draw.circle(screen, CYAN, (int(cockpit_pos[0]), int(cockpit_pos[1])), 2)
        
        # Draw wing details
        pygame.draw.line(screen, accent_color, 
                        (int(self.x), int(self.y)), 
                        (int(left_wing[0]), int(left_wing[1])), 2)
        pygame.draw.line(screen, accent_color, 
                        (int(self.x), int(self.y)), 
                        (int(right_wing[0]), int(right_wing[1])), 2)
