"""
Enemy classes
"""

import pygame
import math
import random
from constants import *


# Global assets manager (will be set by game)
assets_manager = None

def set_assets_manager(manager):
    """Set the global assets manager"""
    global assets_manager
    assets_manager = manager


class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = ENEMY_SIZE
        self.speed = ENEMY_SPEED
        self.base_speed = ENEMY_SPEED  # Store original speed
        self.health = ENEMY_HEALTH
        self.max_health = ENEMY_HEALTH
        self.active = True
        self.color = RED
        
        # Slow effect from shockwave
        self.slowed = False
        self.slow_timer = 0
        self.slow_duration = 900  # 0.9 seconds in milliseconds
        self.slow_multiplier = 0.25  # 75% slow = 25% speed remaining
        
    def apply_slow(self):
        """Apply slow effect from shockwave"""
        self.slowed = True
        self.slow_timer = pygame.time.get_ticks()
        self.speed = self.base_speed * self.slow_multiplier
    
    def update(self, player_x, player_y):
        """Move towards player"""
        # Update slow effect
        if self.slowed:
            if pygame.time.get_ticks() - self.slow_timer > self.slow_duration:
                self.slowed = False
                self.speed = self.base_speed
        
        # Calculate direction to player
        dx = player_x - self.x
        dy = player_y - self.y
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > 0:
            # Normalize and move
            self.x += (dx / distance) * self.speed
            self.y += (dy / distance) * self.speed
    
    def take_damage(self, damage):
        """Take damage, returns True if dead"""
        self.health -= damage
        if self.health <= 0:
            self.active = False
            return True
        return False
    
    def draw(self, screen):
        """Draw enemy as an angry asteroid"""
        # Try to use sprite if available
        if assets_manager:
            asteroid_sprite = assets_manager.get_asset('asteroid_angry')
            if asteroid_sprite:
                # Scale to match enemy size
                scaled_sprite = pygame.transform.scale(asteroid_sprite, (self.size * 2, self.size * 2))
                rect = scaled_sprite.get_rect(center=(int(self.x), int(self.y)))
                screen.blit(scaled_sprite, rect)
                
                # Draw health bar
                if self.health < self.max_health:
                    bar_width = self.size * 2
                    bar_height = 5
                    bar_x = self.x - self.size
                    bar_y = self.y - self.size - 10
                    pygame.draw.rect(screen, DARK_RED, (bar_x, bar_y, bar_width, bar_height))
                    health_width = (self.health / self.max_health) * bar_width
                    pygame.draw.rect(screen, GREEN, (bar_x, bar_y, health_width, bar_height))
                
                return  # Done drawing with sprite
        
        # Fallback to procedural rendering
        import random
        # Create jagged rock shape
        points = []
        num_points = 8
        random.seed(int(self.x * 100 + self.y * 100))  # Consistent shape per enemy
        
        for i in range(num_points):
            angle = (i / num_points) * 2 * math.pi
            # Vary the radius to make it jagged
            radius_variance = random.uniform(0.7, 1.0)
            radius = self.size * radius_variance
            px = self.x + radius * math.cos(angle)
            py = self.y + radius * math.sin(angle)
            points.append((int(px), int(py)))
        
        # Draw rock body (filled)
        pygame.draw.polygon(screen, self.color, points)
        # Draw rock outline
        pygame.draw.polygon(screen, GRAY, points, 2)
        
        # Draw some crater details
        for i in range(3):
            crater_angle = (i / 3) * 2 * math.pi
            crater_dist = self.size * 0.4
            crater_x = self.x + crater_dist * math.cos(crater_angle)
            crater_y = self.y + crater_dist * math.sin(crater_angle)
            pygame.draw.circle(screen, BLACK, (int(crater_x), int(crater_y)), 
                             max(2, self.size // 8), 1)
        
        # Draw health bar
        if self.health < self.max_health:
            bar_width = self.size * 2
            bar_height = 5
            bar_x = self.x - self.size
            bar_y = self.y - self.size - 10
            
            # Background
            pygame.draw.rect(screen, DARK_RED, 
                           (bar_x, bar_y, bar_width, bar_height))
            # Health
            health_width = (self.health / self.max_health) * bar_width
            pygame.draw.rect(screen, GREEN, 
                           (bar_x, bar_y, health_width, bar_height))
    
    def get_rect(self):
        """Get collision rectangle"""
        return pygame.Rect(self.x - self.size, self.y - self.size,
                          self.size * 2, self.size * 2)


class FastEnemy(Enemy):
    """Faster but weaker enemy with red glow"""
    def __init__(self, x, y):
        super().__init__(x, y)
        self.speed = ENEMY_SPEED * 1.5
        self.base_speed = self.speed  # Update base speed
        self.health = ENEMY_HEALTH // 2
        self.max_health = self.health
        self.size = ENEMY_SIZE - 5
        self.color = ORANGE
    
    def draw(self, screen):
        """Draw fast asteroid with red glow"""
        import random
        
        # Draw pulsing red glow around the asteroid
        pulse = int(15 + 10 * abs(math.sin(pygame.time.get_ticks() * 0.008)))
        
        # Multiple layers of red glow
        for i in range(3):
            glow_size = self.size + pulse + (i * 8)
            alpha = 80 - (i * 20)
            glow_surface = pygame.Surface((glow_size * 2, glow_size * 2), pygame.SRCALPHA)
            pygame.draw.circle(glow_surface, (255, 0, 0, alpha), (glow_size, glow_size), glow_size)
            screen.blit(glow_surface, (self.x - glow_size, self.y - glow_size))
        
        # Create jagged rock shape (same as parent but with orange color)
        points = []
        num_points = 8
        random.seed(int(self.x * 100 + self.y * 100))
        
        for i in range(num_points):
            angle = (i / num_points) * 2 * math.pi
            radius_variance = random.uniform(0.7, 1.0)
            radius = self.size * radius_variance
            px = self.x + radius * math.cos(angle)
            py = self.y + radius * math.sin(angle)
            points.append((int(px), int(py)))
        
        # Draw rock body (filled) - brighter orange for visibility
        pygame.draw.polygon(screen, (255, 100, 0), points)  # Bright orange
        # Draw rock outline in red to match glow
        pygame.draw.polygon(screen, (255, 50, 50), points, 2)
        
        # Draw some crater details
        for i in range(3):
            crater_angle = (i / 3) * 2 * math.pi
            crater_dist = self.size * 0.4
            crater_x = self.x + crater_dist * math.cos(crater_angle)
            crater_y = self.y + crater_dist * math.sin(crater_angle)
            pygame.draw.circle(screen, (100, 0, 0), (int(crater_x), int(crater_y)), 
                             max(2, self.size // 8), 1)
        
        # Draw health bar
        if self.health < self.max_health:
            bar_width = self.size * 2
            bar_height = 5
            bar_x = self.x - self.size
            bar_y = self.y - self.size - 10
            
            pygame.draw.rect(screen, DARK_RED, 
                           (bar_x, bar_y, bar_width, bar_height))
            health_width = (self.health / self.max_health) * bar_width
            pygame.draw.rect(screen, GREEN, 
                           (bar_x, bar_y, health_width, bar_height))


class TankEnemy(Enemy):
    """Slower but tougher enemy"""
    def __init__(self, x, y):
        super().__init__(x, y)
        self.speed = ENEMY_SPEED * 0.7
        self.base_speed = self.speed  # Update base speed
        self.health = ENEMY_HEALTH * 2
        self.max_health = self.health
        self.size = ENEMY_SIZE + 5
        self.color = PURPLE


class Boss(Enemy):
    """Boss enemy"""
    def __init__(self, x, y):
        super().__init__(x, y)
        self.size = BOSS_SIZE
        self.speed = BOSS_SPEED
        self.base_speed = BOSS_SPEED  # Update base speed
        self.health = BOSS_HEALTH
        self.max_health = BOSS_HEALTH
        self.color = DARK_RED
        self.shoot_timer = 0
        self.shoot_interval = 1000  # Shoot every second
        
    def update(self, player_x, player_y):
        """Boss movement pattern - circle around player"""
        # Calculate direction to player
        dx = player_x - self.x
        dy = player_y - self.y
        distance = math.sqrt(dx**2 + dy**2)
        
        # Keep distance from player
        target_distance = 200
        
        if distance > target_distance + 50:
            # Move towards player
            if distance > 0:
                self.x += (dx / distance) * self.speed
                self.y += (dy / distance) * self.speed
        elif distance < target_distance - 50:
            # Move away from player
            if distance > 0:
                self.x -= (dx / distance) * self.speed
                self.y -= (dy / distance) * self.speed
        else:
            # Circle around player
            angle = math.atan2(dy, dx)
            perpendicular = angle + math.pi / 2
            self.x += math.cos(perpendicular) * self.speed
            self.y += math.sin(perpendicular) * self.speed
        
        # Keep in bounds
        self.x = max(self.size, min(SCREEN_WIDTH - self.size, self.x))
        self.y = max(self.size, min(SCREEN_HEIGHT - self.size, self.y))
    
    def can_shoot(self):
        """Check if boss can shoot"""
        current_time = pygame.time.get_ticks()
        if current_time - self.shoot_timer > self.shoot_interval:
            self.shoot_timer = current_time
            return True
        return False
    
    def draw(self, screen):
        """Draw boss as thorned boss or alien octopus"""
        # Try to use thorned boss sprite if available
        if assets_manager:
            thorned_sprite = assets_manager.get_asset('boss_thorned')
            if thorned_sprite:
                # Rotate sprite slowly for effect
                rotation = (pygame.time.get_ticks() * 0.05) % 360
                rotated = pygame.transform.rotate(thorned_sprite, rotation)
                rect = rotated.get_rect(center=(int(self.x), int(self.y)))
                screen.blit(rotated, rect)
                
                # Draw health bar
                bar_width = self.size * 2
                bar_height = 15
                bar_x = self.x - self.size
                bar_y = self.y - self.size - 30
                pygame.draw.rect(screen, BLACK, (bar_x, bar_y, bar_width, bar_height))
                pygame.draw.rect(screen, DARK_RED, (bar_x, bar_y, bar_width, bar_height), 2)
                health_width = (self.health / self.max_health) * bar_width
                pygame.draw.rect(screen, RED, (bar_x, bar_y, health_width, bar_height))
                
                return  # Done drawing with sprite
        
        # Fallback to procedural rendering
        # Pulsing effect
        pulse = int(5 * math.sin(pygame.time.get_ticks() * 0.005))
        time_offset = pygame.time.get_ticks() * 0.003
        
        # Draw tentacles (8 of them, animated)
        for i in range(8):
            angle = (i / 8) * 2 * math.pi + time_offset
            
            # Draw wavy tentacle
            tentacle_segments = 5
            for seg in range(tentacle_segments):
                t = seg / tentacle_segments
                distance = self.size * 0.7 + (self.size * 0.8 * t)
                
                # Add wave motion
                wave = math.sin(time_offset * 2 + seg) * 10
                seg_angle = angle + wave * 0.01
                
                seg_x = self.x + distance * math.cos(seg_angle)
                seg_y = self.y + distance * math.sin(seg_angle)
                
                # Tentacle gets thinner towards end
                thickness = int((1 - t) * 8) + 2
                pygame.draw.circle(screen, self.color, (int(seg_x), int(seg_y)), thickness)
        
        # Draw outer glow
        pygame.draw.circle(screen, ORANGE, (int(self.x), int(self.y)), 
                         self.size + pulse + 5, 2)
        
        # Draw boss head/body (octopus head)
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), 
                         self.size + pulse)
        pygame.draw.circle(screen, PURPLE, (int(self.x), int(self.y)), 
                         self.size + pulse, 3)
        
        # Draw eyes
        eye_offset = self.size // 3
        # Left eye
        pygame.draw.circle(screen, YELLOW, 
                         (int(self.x - eye_offset), int(self.y - eye_offset)), 
                         self.size // 6)
        pygame.draw.circle(screen, BLACK, 
                         (int(self.x - eye_offset), int(self.y - eye_offset)), 
                         self.size // 12)
        # Right eye
        pygame.draw.circle(screen, YELLOW, 
                         (int(self.x + eye_offset), int(self.y - eye_offset)), 
                         self.size // 6)
        pygame.draw.circle(screen, BLACK, 
                         (int(self.x + eye_offset), int(self.y - eye_offset)), 
                         self.size // 12)
        
        # Draw health bar (larger)
        bar_width = self.size * 2
        bar_height = 10
        bar_x = self.x - self.size
        bar_y = self.y - self.size - 20
        
        # Background
        pygame.draw.rect(screen, BLACK, 
                       (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(screen, DARK_RED, 
                       (bar_x, bar_y, bar_width, bar_height), 2)
        # Health
        health_width = (self.health / self.max_health) * bar_width
        pygame.draw.rect(screen, RED, 
                       (bar_x, bar_y, health_width, bar_height))


class FastBoss(Boss):
    """Fast Boss - Smaller, faster, shoots more frequently"""
    def __init__(self, x, y):
        super().__init__(x, y)
        self.size = BOSS_SIZE - 20  # Smaller (60 instead of 80)
        self.speed = BOSS_SPEED * 1.8  # Much faster
        self.base_speed = self.speed  # Update base speed
        self.health = BOSS_HEALTH // 2  # Half health (250)
        self.max_health = self.health
        self.shoot_interval = 500  # Shoots twice as fast
        self.color = (255, 100, 255)  # Bright purple
    
    def draw(self, screen):
        """Draw fast boss as a spiked sphere"""
        # Pulsing effect (faster pulse)
        pulse = int(8 * math.sin(pygame.time.get_ticks() * 0.01))
        time_offset = pygame.time.get_ticks() * 0.006
        
        # Draw spikes (12 of them)
        for i in range(12):
            angle = (i / 12) * 2 * math.pi + time_offset
            
            # Draw sharp spike
            spike_length = self.size * 1.2
            spike_x = self.x + spike_length * math.cos(angle)
            spike_y = self.y + spike_length * math.sin(angle)
            
            # Spike triangle
            base_offset = 0.1
            base1_x = self.x + self.size * math.cos(angle + base_offset)
            base1_y = self.y + self.size * math.sin(angle + base_offset)
            base2_x = self.x + self.size * math.cos(angle - base_offset)
            base2_y = self.y + self.size * math.sin(angle - base_offset)
            
            pygame.draw.polygon(screen, self.color, 
                              [(int(spike_x), int(spike_y)),
                               (int(base1_x), int(base1_y)),
                               (int(base2_x), int(base2_y))])
        
        # Draw outer glow
        pygame.draw.circle(screen, (255, 0, 255), (int(self.x), int(self.y)), 
                         self.size + pulse + 5, 2)
        
        # Draw boss body (sphere)
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), 
                         self.size + pulse)
        pygame.draw.circle(screen, (200, 0, 200), (int(self.x), int(self.y)), 
                         self.size + pulse, 3)
        
        # Draw multiple eyes in a circle
        for i in range(6):
            eye_angle = (i / 6) * 2 * math.pi + time_offset
            eye_dist = self.size * 0.5
            eye_x = self.x + eye_dist * math.cos(eye_angle)
            eye_y = self.y + eye_dist * math.sin(eye_angle)
            
            pygame.draw.circle(screen, YELLOW, (int(eye_x), int(eye_y)), self.size // 8)
            pygame.draw.circle(screen, RED, (int(eye_x), int(eye_y)), self.size // 16)
        
        # Draw health bar
        bar_width = self.size * 2
        bar_height = 10
        bar_x = self.x - self.size
        bar_y = self.y - self.size - 20
        
        pygame.draw.rect(screen, BLACK, (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(screen, DARK_RED, (bar_x, bar_y, bar_width, bar_height), 2)
        health_width = (self.health / self.max_health) * bar_width
        pygame.draw.rect(screen, RED, (bar_x, bar_y, health_width, bar_height))


class TankBoss(Boss):
    """Tank Boss - Huge, slow, lots of health"""
    def __init__(self, x, y):
        super().__init__(x, y)
        self.size = BOSS_SIZE + 30  # Much bigger (110 instead of 80)
        self.speed = BOSS_SPEED * 0.6  # Slower
        self.base_speed = self.speed  # Update base speed
        self.health = BOSS_HEALTH * 2  # Double health (1000)
        self.max_health = self.health
        self.shoot_interval = 1500  # Shoots slower
        self.color = (100, 255, 100)  # Bright green
    
    def draw(self, screen):
        """Draw tank boss as a massive crystal formation"""
        # Slow pulse
        pulse = int(10 * math.sin(pygame.time.get_ticks() * 0.003))
        time_offset = pygame.time.get_ticks() * 0.001
        
        # Draw armor plates (hexagonal layers)
        for layer in range(3):
            layer_size = self.size - (layer * 15) + pulse
            
            # Draw hexagon
            points = []
            for i in range(6):
                angle = (i / 6) * 2 * math.pi + time_offset
                px = self.x + layer_size * math.cos(angle)
                py = self.y + layer_size * math.sin(angle)
                points.append((int(px), int(py)))
            
            # Color gets darker for inner layers
            shade = 255 - (layer * 50)
            color = (0, shade, 0)
            pygame.draw.polygon(screen, color, points)
            pygame.draw.polygon(screen, (0, 255, 0), points, 3)
        
        # Draw outer energy shield
        pygame.draw.circle(screen, (0, 255, 100), (int(self.x), int(self.y)), 
                         self.size + pulse + 10, 3)
        
        # Draw core crystals
        for i in range(4):
            crystal_angle = (i / 4) * 2 * math.pi + time_offset * 2
            crystal_dist = self.size * 0.4
            crystal_x = self.x + crystal_dist * math.cos(crystal_angle)
            crystal_y = self.y + crystal_dist * math.sin(crystal_angle)
            
            # Crystal shape (diamond)
            crystal_points = [
                (int(crystal_x), int(crystal_y - 10)),
                (int(crystal_x + 8), int(crystal_y)),
                (int(crystal_x), int(crystal_y + 10)),
                (int(crystal_x - 8), int(crystal_y))
            ]
            pygame.draw.polygon(screen, CYAN, crystal_points)
            pygame.draw.polygon(screen, WHITE, crystal_points, 2)
        
        # Draw central eye
        pygame.draw.circle(screen, RED, (int(self.x), int(self.y)), self.size // 5)
        pygame.draw.circle(screen, YELLOW, (int(self.x), int(self.y)), self.size // 10)
        
        # Draw health bar (extra large)
        bar_width = self.size * 2
        bar_height = 15
        bar_x = self.x - self.size
        bar_y = self.y - self.size - 30
        
        pygame.draw.rect(screen, BLACK, (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(screen, DARK_RED, (bar_x, bar_y, bar_width, bar_height), 2)
        health_width = (self.health / self.max_health) * bar_width
        pygame.draw.rect(screen, RED, (bar_x, bar_y, health_width, bar_height))
