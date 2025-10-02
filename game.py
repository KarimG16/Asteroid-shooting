"""
Main game logic and state management
"""

import pygame
import random
import math
from constants import *
from player import Player
from enemy import Enemy, FastEnemy, TankEnemy, Boss, FastBoss, TankBoss
from bullet import Bullet
from powerup import PowerUp
from particle import create_explosion
from shockwave import Shockwave
from abilities import AbilityManager, RapidFireAbility
from assets_manager import AssetsManager
import player as player_module
import enemy as enemy_module


class Game:
    def __init__(self):
        # Initialize assets manager
        self.assets_manager = AssetsManager()
        player_module.set_assets_manager(self.assets_manager)
        enemy_module.set_assets_manager(self.assets_manager)
        
        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.bullets = []
        self.enemies = []
        self.powerups = []
        self.particles = []
        self.shockwaves = []  # Track active shockwaves
        self.score = 0
        self.high_score = 0
        self.wave = 1
        self.game_over = False
        self.paused = False
        self.mouse_movement_mode = True  # Default to mouse mode for laptops
        self.auto_shoot_active = False  # Track auto-shoot status for UI
        
        # Wave and progression system
        self.ability_manager = AbilityManager()
        self.show_ability_menu = False
        self.waves_completed = 0  # Waves completed (0-2, then boss)
        self.total_waves = 3  # Total waves before boss (3 waves = 60 kills)
        self.wave_complete = False  # Flag for wave completion
        self.kills_this_wave = 0  # Track kills in current wave
        self.kills_needed_per_wave = 20  # 20 asteroids per wave
        self.bosses_defeated = 0  # Track total bosses defeated
        self.bosses_needed_for_ability = 3  # Need to defeat 3 bosses to unlock abilities
        
        # Timers
        self.enemy_spawn_timer = 0
        self.powerup_spawn_timer = 0
        self.boss_spawned = False
        self.boss = None
        self.last_boss_time = 0  # Track when last boss was defeated
        self.boss_count = 0  # Track how many bosses spawned
        
        # Boss warning system
        self.boss_warning_active = False
        self.boss_warning_timer = 0
        self.boss_warning_duration = 5000  # 5 seconds warning
        self.boss_spawn_location = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        
        # Generate space background
        self.stars = self.generate_stars(200)  # 200 stars
        self.nebula_clouds = self.generate_nebula()
        
    def reset(self):
        """Reset game state"""
        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.bullets = []
        self.enemies = []
        self.powerups = []
        self.particles = []
        if self.score > self.high_score:
            self.high_score = self.score
        self.score = 0
        self.wave = 1
        self.game_over = False
        self.paused = False
        self.enemy_spawn_timer = 0
        self.powerup_spawn_timer = 0
        self.boss_spawned = False
        self.boss = None
    
    def spawn_enemy(self):
        """Spawn an enemy at screen edge"""
        side = random.choice(['top', 'bottom', 'left', 'right'])
        
        if side == 'top':
            x = random.randint(0, SCREEN_WIDTH)
            y = -ENEMY_SIZE
        elif side == 'bottom':
            x = random.randint(0, SCREEN_WIDTH)
            y = SCREEN_HEIGHT + ENEMY_SIZE
        elif side == 'left':
            x = -ENEMY_SIZE
            y = random.randint(0, SCREEN_HEIGHT)
        else:  # right
            x = SCREEN_WIDTH + ENEMY_SIZE
            y = random.randint(0, SCREEN_HEIGHT)
        
        # Spawn different enemy types based on wave
        rand = random.random()
        if self.wave >= 3 and rand < 0.3:
            enemy = TankEnemy(x, y)
        elif self.wave >= 2 and rand < 0.5:
            enemy = FastEnemy(x, y)
        else:
            enemy = Enemy(x, y)
        
        self.enemies.append(enemy)
    
    def spawn_boss(self):
        """Spawn a boss with random type"""
        x = SCREEN_WIDTH // 2
        y = SCREEN_HEIGHT // 2
        
        # Create different boss types
        boss_type = self.boss_count % 3  # Cycle through 3 boss types
        
        if boss_type == 0:
            # Octopus boss (original)
            self.boss = Boss(x, y)
        elif boss_type == 1:
            # Fast shooting boss
            self.boss = FastBoss(x, y)
        else:
            # Tank boss
            self.boss = TankBoss(x, y)
        
        self.enemies.append(self.boss)
        self.boss_spawned = True
        self.boss_count += 1
    
    def update(self, dt, keys, mouse_pos, mouse_pressed):
        """Update game state"""
        if self.game_over or self.paused:
            return
        
        current_time = pygame.time.get_ticks()
        
        # Update player
        self.player.update(keys, mouse_pos, self.mouse_movement_mode)
        
        # Player shooting
        if mouse_pressed and self.player.shoot():
            bullet = Bullet(self.player.x, self.player.y, self.player.angle, True)
            self.bullets.append(bullet)
        
        # Update bullets
        for bullet in self.bullets[:]:
            bullet.update()
            if not bullet.active:
                self.bullets.remove(bullet)
        
        # Spawn enemies
        if current_time - self.enemy_spawn_timer > ENEMY_SPAWN_RATE:
            if len(self.enemies) < MAX_ENEMIES:
                self.spawn_enemy()
            self.enemy_spawn_timer = current_time
        
        # Check if wave is complete (kill-based instead of time-based)
        if self.kills_this_wave >= self.kills_needed_per_wave:
            self.waves_completed += 1
            self.kills_this_wave = 0  # Reset kill counter
            self.wave += 1
        
        # Boss spawning after completing 15 waves
        can_spawn_boss = (
            self.waves_completed >= self.total_waves and 
            not self.boss_spawned and 
            not self.boss_warning_active
        )
        
        if can_spawn_boss:
            # Start boss warning
            self.boss_warning_active = True
            self.boss_warning_timer = current_time
            self.boss_spawn_location = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        
        # Check if warning period is over
        if self.boss_warning_active and current_time - self.boss_warning_timer >= self.boss_warning_duration:
            self.boss_warning_active = False
            self.spawn_boss()
        
        # Update enemies
        for enemy in self.enemies[:]:
            enemy.update(self.player.x, self.player.y)
            
            # Boss shooting
            if isinstance(enemy, Boss) and enemy.can_shoot():
                # Shoot 8 bullets in a circle
                for i in range(8):
                    angle = (i / 8) * 2 * math.pi
                    bullet = Bullet(enemy.x, enemy.y, angle, False)
                    self.bullets.append(bullet)
            
            # Check collision with player
            if self.check_collision(enemy.get_rect(), 
                                   pygame.Rect(self.player.x - self.player.size,
                                             self.player.y - self.player.size,
                                             self.player.size * 2, 
                                             self.player.size * 2)):
                # Balanced damage - 10 damage per hit for all asteroids
                damage = 10
                if self.player.take_damage(damage):
                    self.game_over = True
                    self.particles.extend(create_explosion(self.player.x, 
                                                          self.player.y, GREEN, 30))
        
        # Bullet collisions
        for bullet in self.bullets[:]:
            if not bullet.active:
                continue
            
            if bullet.is_player:
                # Check bullet hit enemy
                for enemy in self.enemies[:]:
                    if self.check_collision(bullet.get_rect(), enemy.get_rect()):
                        bullet.active = False
                        if enemy.take_damage(bullet.damage):
                            # Enemy died
                            if isinstance(enemy, (Boss, FastBoss, TankBoss)):
                                self.score += SCORE_PER_BOSS
                                self.boss_spawned = False
                                self.boss = None
                                self.last_boss_time = pygame.time.get_ticks()  # Record boss defeat time
                                self.wave += 1
                                self.waves_completed = 0  # Reset wave counter after boss
                                self.bosses_defeated += 1  # Track total bosses defeated
                                
                                # Only show ability menu after defeating 3 bosses
                                if self.bosses_defeated >= self.bosses_needed_for_ability:
                                    self.wave_complete = True  # Trigger ability unlock screen
                                    self.bosses_defeated = 0  # Reset counter for next set of abilities
                                
                                self.particles.extend(create_explosion(enemy.x, 
                                                                      enemy.y, 
                                                                      ORANGE, 50))
                                
                                # Create massive shockwave from boss explosion
                                shockwave = Shockwave(enemy.x, enemy.y, max_radius=400)
                                self.shockwaves.append(shockwave)
                                
                                # Boss always drops health
                                health_powerup = PowerUp(enemy.x, enemy.y, "health")
                                self.powerups.append(health_powerup)
                            else:
                                self.score += SCORE_PER_ENEMY
                                self.kills_this_wave += 1  # Track asteroid kills
                                self.particles.extend(create_explosion(enemy.x, 
                                                                      enemy.y, RED, 15))
                                # 20% chance to drop health on normal enemy death
                                if random.random() < 0.2:
                                    health_powerup = PowerUp(enemy.x, enemy.y, "health")
                                    self.powerups.append(health_powerup)
                            self.enemies.remove(enemy)
                        break
            else:
                # Enemy bullet hit player (boss bullets do only 10 damage)
                player_rect = pygame.Rect(self.player.x - self.player.size,
                                        self.player.y - self.player.size,
                                        self.player.size * 2, self.player.size * 2)
                if self.check_collision(bullet.get_rect(), player_rect):
                    bullet.active = False
                    if self.player.take_damage(10):  # Boss bullets do 10 damage (same as asteroids)
                        self.game_over = True
                        self.particles.extend(create_explosion(self.player.x, 
                                                              self.player.y, GREEN, 30))
        
        # Spawn power-ups
        if current_time - self.powerup_spawn_timer > POWERUP_SPAWN_RATE:
            powerup = PowerUp.spawn_random(self.enemies)
            self.powerups.append(powerup)
            self.powerup_spawn_timer = current_time
        
        # Check power-up collection
        for powerup in self.powerups[:]:
            player_rect = pygame.Rect(self.player.x - self.player.size,
                                     self.player.y - self.player.size,
                                     self.player.size * 2, self.player.size * 2)
            if self.check_collision(powerup.get_rect(), player_rect):
                if powerup.type == "health":
                    self.player.heal(50)  # Increased from 30 to 50 for better survivability
                elif powerup.type == "rapid_fire":
                    self.player.activate_rapid_fire()
                elif powerup.type == "shield":
                    self.player.activate_shield()
                self.powerups.remove(powerup)
        
        # Update particles
        for particle in self.particles[:]:
            particle.update()
            if not particle.active:
                self.particles.remove(particle)
        
        # Update shockwaves and apply effects
        for shockwave in self.shockwaves[:]:
            shockwave.update(dt)
            
            # Check if shockwave hits enemies
            for enemy in self.enemies:
                enemy_id = id(enemy)
                if shockwave.check_entity_hit(enemy.x, enemy.y, enemy_id):
                    enemy.apply_slow()
            
            # Check if shockwave hits player
            if shockwave.check_entity_hit(self.player.x, self.player.y):
                self.player.apply_slow()
            
            if not shockwave.active:
                self.shockwaves.remove(shockwave)
    
    def generate_stars(self, count):
        """Generate random stars for background"""
        stars = []
        for _ in range(count):
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            size = random.choice([1, 1, 1, 2, 2, 3])  # Mostly small stars
            brightness = random.randint(150, 255)
            twinkle_offset = random.uniform(0, 6.28)  # Random phase for twinkling
            stars.append({
                'x': x, 'y': y, 'size': size, 
                'brightness': brightness,
                'twinkle_offset': twinkle_offset
            })
        return stars
    
    def generate_nebula(self):
        """Generate nebula clouds for background"""
        clouds = []
        for _ in range(5):  # 5 nebula clouds
            x = random.randint(-100, SCREEN_WIDTH + 100)
            y = random.randint(-100, SCREEN_HEIGHT + 100)
            size = random.randint(150, 300)
            # Random purple/blue/pink colors
            color_choice = random.choice([
                (100, 50, 150, 30),   # Purple
                (50, 50, 150, 30),    # Blue
                (150, 50, 100, 30),   # Pink
            ])
            clouds.append({'x': x, 'y': y, 'size': size, 'color': color_choice})
        return clouds
    
    def check_collision(self, rect1, rect2):
        """Check collision between two rectangles"""
        return rect1.colliderect(rect2)
    
    def draw(self, screen):
        """Draw game elements"""
        # Draw deep space background (dark blue to black gradient)
        for y in range(0, SCREEN_HEIGHT, 10):
            darkness = int(255 * (y / SCREEN_HEIGHT))
            color = (0, 0, max(0, 30 - darkness // 8))
            pygame.draw.rect(screen, color, (0, y, SCREEN_WIDTH, 10))
        
        # Boss warning flash effect (BEFORE everything else so it's in background)
        if self.boss_warning_active:
            flash_alpha = int(128 * abs(math.sin(pygame.time.get_ticks() * 0.01)))
            
            # Red flash overlay on entire screen
            warning_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            warning_surface.fill((255, 0, 0, flash_alpha // 2))
            screen.blit(warning_surface, (0, 0))
            
            # Flashing spot where boss will spawn
            spawn_flash = int(50 + 50 * abs(math.sin(pygame.time.get_ticks() * 0.015)))
            for radius in range(100, 20, -20):
                alpha = int((100 - radius) * 1.5)
                danger_surface = pygame.Surface((radius * 2, radius * 2), pygame.SRCALPHA)
                pygame.draw.circle(danger_surface, (255, 0, 0, alpha), (radius, radius), radius)
                screen.blit(danger_surface, 
                          (self.boss_spawn_location[0] - radius, 
                           self.boss_spawn_location[1] - radius))
        
        # Draw nebula clouds (semi-transparent)
        for cloud in self.nebula_clouds:
            # Create a surface with alpha for transparency
            s = pygame.Surface((cloud['size'] * 2, cloud['size'] * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, cloud['color'], (cloud['size'], cloud['size']), cloud['size'])
            screen.blit(s, (cloud['x'] - cloud['size'], cloud['y'] - cloud['size']))
        
        # Draw twinkling stars
        current_time = pygame.time.get_ticks()
        for star in self.stars:
            # Twinkling effect
            twinkle = abs(math.sin((current_time * 0.001) + star['twinkle_offset']))
            brightness = int(star['brightness'] * (0.5 + 0.5 * twinkle))
            color = (brightness, brightness, brightness)
            
            if star['size'] == 1:
                screen.set_at((star['x'], star['y']), color)
            else:
                pygame.draw.circle(screen, color, (star['x'], star['y']), star['size'])
        
        # Draw particles
        for particle in self.particles:
            particle.draw(screen)
        
        # Draw shockwaves
        for shockwave in self.shockwaves:
            shockwave.draw(screen)
        
        # Draw power-ups
        for powerup in self.powerups:
            powerup.draw(screen)
        
        # Draw bullets
        for bullet in self.bullets:
            bullet.draw(screen)
        
        # Draw enemies
        for enemy in self.enemies:
            enemy.draw(screen)
        
        # Draw player
        if not self.game_over:
            self.player.draw(screen)
        
        # Draw UI
        self.draw_ui(screen)
    
    def draw_ui(self, screen):
        """Draw user interface"""
        font = pygame.font.Font(None, 36)
        small_font = pygame.font.Font(None, 24)
        
        # Score
        score_text = font.render(f"Score: {self.score}", True, WHITE)
        screen.blit(score_text, (10, 10))
        
        # High Score
        high_score_text = small_font.render(f"High Score: {self.high_score}", 
                                           True, YELLOW)
        screen.blit(high_score_text, (10, 50))
        
        # Wave and kills progress
        wave_text = font.render(f"Wave: {self.wave}", True, WHITE)
        screen.blit(wave_text, (SCREEN_WIDTH - 200, 10))
        
        # Show kill progress towards next wave/boss
        if self.waves_completed < self.total_waves:
            progress_text = small_font.render(
                f"Kills: {self.kills_this_wave}/{self.kills_needed_per_wave} | Waves until Boss: {self.total_waves - self.waves_completed}", 
                True, CYAN)
            screen.blit(progress_text, (SCREEN_WIDTH - 450, 50))
        else:
            boss_ready = small_font.render("BOSS READY!", True, RED)
            screen.blit(boss_ready, (SCREEN_WIDTH - 200, 50))
        
        # Show boss defeat progress towards ability unlock
        boss_progress_text = small_font.render(
            f"Bosses Defeated: {self.bosses_defeated}/{self.bosses_needed_for_ability}", 
            True, YELLOW)
        screen.blit(boss_progress_text, (10, 80))
        
        # Health bar
        bar_width = 200
        bar_height = 20
        bar_x = 10
        bar_y = SCREEN_HEIGHT - 40
        
        # Background
        pygame.draw.rect(screen, DARK_RED, (bar_x, bar_y, bar_width, bar_height))
        # Health
        health_width = (self.player.health / self.player.max_health) * bar_width
        pygame.draw.rect(screen, GREEN, (bar_x, bar_y, health_width, bar_height))
        # Border
        pygame.draw.rect(screen, WHITE, (bar_x, bar_y, bar_width, bar_height), 2)
        
        # Health text
        health_text = small_font.render(
            f"Health: {int(self.player.health)}/{self.player.max_health}", 
            True, WHITE)
        screen.blit(health_text, (bar_x + 5, bar_y - 20))
        
        # Power-up indicators
        indicator_y = 50
        if self.player.rapid_fire:
            rapid_text = small_font.render("RAPID FIRE!", True, YELLOW)
            screen.blit(rapid_text, (SCREEN_WIDTH - 150, indicator_y))
            indicator_y += 30
        
        if self.player.shield:
            shield_text = small_font.render("SHIELD!", True, CYAN)
            screen.blit(shield_text, (SCREEN_WIDTH - 150, indicator_y))
            indicator_y += 30
        
        # Auto-shoot indicator (for touchpad mode)
        if self.auto_shoot_active and self.mouse_movement_mode:
            auto_text = small_font.render("AUTO-SHOOT ON", True, GREEN)
            screen.blit(auto_text, (SCREEN_WIDTH - 180, indicator_y))
        
        # Game over
        if self.game_over:
            big_font = pygame.font.Font(None, 72)
            game_over_text = big_font.render("GAME OVER", True, RED)
            text_rect = game_over_text.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(game_over_text, text_rect)
            
            restart_text = font.render("Press R to Restart or ESC to Quit", 
                                      True, WHITE)
            restart_rect = restart_text.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
            screen.blit(restart_text, restart_rect)
        
        # Paused
        if self.paused:
            big_font = pygame.font.Font(None, 72)
            paused_text = big_font.render("PAUSED", True, YELLOW)
            text_rect = paused_text.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(paused_text, text_rect)
        
        # Boss warning message
        if self.boss_warning_active:
            warning_font = pygame.font.Font(None, 100)
            flash = int(pygame.time.get_ticks() / 200) % 2  # Flash on/off
            if flash:
                warning_text = warning_font.render("⚠ BOSS INCOMING ⚠", True, RED)
                warning_rect = warning_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
                
                # Draw shadow for visibility
                shadow = warning_font.render("⚠ BOSS INCOMING ⚠", True, BLACK)
                shadow_rect = shadow.get_rect(center=(SCREEN_WIDTH // 2 + 3, SCREEN_HEIGHT // 2 + 3))
                screen.blit(shadow, shadow_rect)
                screen.blit(warning_text, warning_rect)
                
                # Countdown
                time_left = (self.boss_warning_duration - (pygame.time.get_ticks() - self.boss_warning_timer)) // 1000 + 1
                countdown_text = font.render(f"{time_left}", True, RED)
                countdown_rect = countdown_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
                screen.blit(countdown_text, countdown_rect)
        
        # Control mode indicator
        if self.mouse_movement_mode:
            control_text = small_font.render(
                "TOUCHPAD MODE | M: Keyboard | SPACE: Auto-Shoot | F: Fullscreen", 
                True, CYAN)
        else:
            control_text = small_font.render(
                "KEYBOARD MODE | M: Touchpad | F: Fullscreen", 
                True, CYAN)
        screen.blit(control_text, (10, SCREEN_HEIGHT - 30))
