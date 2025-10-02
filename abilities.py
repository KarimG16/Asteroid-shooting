"""
Ability system for player upgrades
"""

import pygame
from constants import *


class Ability:
    """Base class for abilities"""
    def __init__(self, name, description, cost, icon):
        self.name = name
        self.description = description
        self.cost = cost  # Wave points needed to unlock
        self.icon = icon
        self.unlocked = False
        self.active = False
    
    def unlock(self):
        """Unlock this ability"""
        self.unlocked = True
    
    def activate(self):
        """Activate the ability"""
        if self.unlocked:
            self.active = True
    
    def deactivate(self):
        """Deactivate the ability"""
        self.active = False


class RapidFireAbility(Ability):
    """Rapid fire ability - faster shooting but lower damage"""
    def __init__(self):
        super().__init__(
            name="Rapid Fire",
            description="Fire rate +100%, Damage -30%",
            cost=1,  # Unlocked after first wave
            icon="🔥"
        )
        self.fire_rate_multiplier = 0.5  # 50% of normal = twice as fast
        self.damage_multiplier = 0.7  # 70% damage


class PiercingShotsAbility(Ability):
    """Piercing shots - bullets go through enemies"""
    def __init__(self):
        super().__init__(
            name="Piercing Shots",
            description="Bullets pierce through enemies",
            cost=3,  # Unlocked after 3 waves
            icon="➡️"
        )


class ShieldRegenAbility(Ability):
    """Shield regeneration - slowly regenerate health"""
    def __init__(self):
        super().__init__(
            name="Shield Regen",
            description="Regenerate 1 HP every 2 seconds",
            cost=2,  # Unlocked after 2 waves
            icon="💚"
        )
        self.regen_interval = 2000  # 2 seconds
        self.regen_amount = 1
        self.last_regen = 0


class SpeedBoostAbility(Ability):
    """Speed boost - permanent movement speed increase"""
    def __init__(self):
        super().__init__(
            name="Speed Boost",
            description="Movement speed +25%",
            cost=2,  # Unlocked after 2 waves
            icon="⚡"
        )
        self.speed_multiplier = 1.25


class MultiShotAbility(Ability):
    """Multi-shot - fire 3 bullets at once"""
    def __init__(self):
        super().__init__(
            name="Multi-Shot",
            description="Fire 3 bullets at once",
            cost=5,  # Unlocked after 5 waves
            icon="🔱"
        )
        self.bullet_count = 3
        self.spread_angle = 0.3  # Radians


class ExplosiveBulletsAbility(Ability):
    """Explosive bullets - create small explosions on impact"""
    def __init__(self):
        super().__init__(
            name="Explosive Rounds",
            description="Bullets create small explosions",
            cost=4,  # Unlocked after 4 waves
            icon="💥"
        )
        self.explosion_radius = 50
        self.explosion_damage = 15


class LifeStealAbility(Ability):
    """Life steal - recover health on kills"""
    def __init__(self):
        super().__init__(
            name="Life Steal",
            description="Heal 5 HP on enemy kill",
            cost=6,  # Unlocked after 6 waves
            icon="🩸"
        )
        self.heal_per_kill = 5


class MaxHealthAbility(Ability):
    """Increased max health"""
    def __init__(self):
        super().__init__(
            name="Fortified Hull",
            description="Max health +50",
            cost=3,  # Unlocked after 3 waves
            icon="❤️"
        )
        self.health_bonus = 50


class AbilityManager:
    """Manages all abilities and unlocks"""
    def __init__(self):
        self.abilities = [
            RapidFireAbility(),
            PiercingShotsAbility(),
            ShieldRegenAbility(),
            SpeedBoostAbility(),
            MultiShotAbility(),
            ExplosiveBulletsAbility(),
            LifeStealAbility(),
            MaxHealthAbility()
        ]
        self.wave_points = 0  # Points earned from completing waves
    
    def add_wave_point(self):
        """Add a wave point (earned after each wave)"""
        self.wave_points += 1
    
    def can_unlock(self, ability):
        """Check if ability can be unlocked"""
        return not ability.unlocked and self.wave_points >= ability.cost
    
    def unlock_ability(self, ability):
        """Unlock an ability"""
        if self.can_unlock(ability):
            ability.unlock()
            return True
        return False
    
    def get_unlocked_abilities(self):
        """Get list of unlocked abilities"""
        return [a for a in self.abilities if a.unlocked]
    
    def get_locked_abilities(self):
        """Get list of locked abilities"""
        return [a for a in self.abilities if not a.unlocked]
    
    def draw_ability_menu(self, screen, show=False):
        """Draw ability unlock menu"""
        if not show:
            return
        
        # Draw semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        screen.blit(overlay, (0, 0))
        
        # Draw title
        title_font = pygame.font.Font(None, 72)
        title = title_font.render("ABILITIES", True, YELLOW)
        screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 50))
        
        # Draw wave points
        points_font = pygame.font.Font(None, 48)
        points_text = points_font.render(f"Wave Points: {self.wave_points}", True, GREEN)
        screen.blit(points_text, (SCREEN_WIDTH // 2 - points_text.get_width() // 2, 130))
        
        # Draw abilities in grid
        ability_font = pygame.font.Font(None, 36)
        desc_font = pygame.font.Font(None, 24)
        
        start_y = 200
        y_spacing = 80
        
        for i, ability in enumerate(self.abilities):
            y = start_y + (i * y_spacing)
            
            # Determine color based on status
            if ability.unlocked:
                color = GREEN
                status = "[UNLOCKED]"
            elif self.can_unlock(ability):
                color = YELLOW
                status = f"[UNLOCK: {ability.cost} pts]"
            else:
                color = DARK_RED
                status = f"[LOCKED: {ability.cost} pts]"
            
            # Draw ability info
            text = f"{ability.icon} {ability.name} - {ability.description}"
            ability_text = ability_font.render(text, True, color)
            screen.blit(ability_text, (100, y))
            
            status_text = ability_font.render(status, True, color)
            screen.blit(status_text, (SCREEN_WIDTH - 350, y))
        
        # Draw instructions
        instruction_font = pygame.font.Font(None, 32)
        instructions = [
            "Press 1-8 to unlock abilities",
            "Press U to toggle this menu",
            "Press ESC to close"
        ]
        
        for i, instruction in enumerate(instructions):
            text = instruction_font.render(instruction, True, WHITE)
            screen.blit(text, (SCREEN_WIDTH // 2 - text.get_width() // 2, 
                              SCREEN_HEIGHT - 120 + (i * 35)))

