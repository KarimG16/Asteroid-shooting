"""
Main menu and ability selection system
"""

import pygame
from constants import *


class Button:
    """Simple button class"""
    def __init__(self, x, y, width, height, text, color, hover_color):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.is_hovered = False
    
    def draw(self, screen, font):
        """Draw the button"""
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, WHITE, self.rect, 3)
        
        text_surface = font.render(self.text, True, WHITE)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
    
    def check_hover(self, mouse_pos):
        """Check if mouse is hovering over button"""
        self.is_hovered = self.rect.collidepoint(mouse_pos)
        return self.is_hovered
    
    def is_clicked(self, mouse_pos):
        """Check if button was clicked"""
        return self.rect.collidepoint(mouse_pos)


class AbilityCard:
    """Card for selecting abilities"""
    def __init__(self, x, y, width, height, ability_name, description, locked=True):
        self.rect = pygame.Rect(x, y, width, height)
        self.ability_name = ability_name
        self.description = description
        self.locked = locked
        self.selected = False
        self.is_hovered = False
    
    def draw(self, screen, font, small_font):
        """Draw the ability card"""
        # Determine colors based on state
        if self.locked:
            bg_color = (40, 40, 40)
            border_color = (100, 100, 100)
        elif self.selected:
            bg_color = (0, 100, 0)
            border_color = (0, 255, 0)
        elif self.is_hovered:
            bg_color = (60, 60, 100)
            border_color = (150, 150, 255)
        else:
            bg_color = (50, 50, 80)
            border_color = WHITE
        
        # Draw card background
        pygame.draw.rect(screen, bg_color, self.rect)
        pygame.draw.rect(screen, border_color, self.rect, 3)
        
        # Draw ability name
        name_text = font.render(self.ability_name, True, WHITE if not self.locked else GRAY)
        name_rect = name_text.get_rect(centerx=self.rect.centerx, top=self.rect.top + 20)
        screen.blit(name_text, name_rect)
        
        # Draw description (word wrap)
        words = self.description.split()
        lines = []
        current_line = []
        
        for word in words:
            current_line.append(word)
            test_line = ' '.join(current_line)
            if small_font.size(test_line)[0] > self.rect.width - 20:
                current_line.pop()
                lines.append(' '.join(current_line))
                current_line = [word]
        if current_line:
            lines.append(' '.join(current_line))
        
        y_offset = self.rect.top + 60
        for line in lines:
            desc_text = small_font.render(line, True, WHITE if not self.locked else GRAY)
            desc_rect = desc_text.get_rect(centerx=self.rect.centerx, top=y_offset)
            screen.blit(desc_text, desc_rect)
            y_offset += 25
        
        # Draw locked indicator
        if self.locked:
            lock_text = font.render("🔒 LOCKED", True, RED)
            lock_rect = lock_text.get_rect(center=self.rect.center)
            screen.blit(lock_text, lock_rect)
        
        # Draw selected indicator
        if self.selected and not self.locked:
            selected_text = small_font.render("✓ SELECTED", True, GREEN)
            selected_rect = selected_text.get_rect(centerx=self.rect.centerx, 
                                                  bottom=self.rect.bottom - 10)
            screen.blit(selected_text, selected_rect)
    
    def check_hover(self, mouse_pos):
        """Check if mouse is hovering over card"""
        self.is_hovered = self.rect.collidepoint(mouse_pos) and not self.locked
        return self.is_hovered
    
    def is_clicked(self, mouse_pos):
        """Check if card was clicked"""
        return self.rect.collidepoint(mouse_pos) and not self.locked


class Menu:
    """Main menu system"""
    def __init__(self):
        self.state = "main"  # main, abilities, game_over
        self.unlocked_abilities = []  # List of unlocked ability names
        self.selected_ability = None  # Currently selected ability
        
        # Create buttons
        button_width = 300
        button_height = 60
        button_x = (SCREEN_WIDTH - button_width) // 2
        
        self.play_button = Button(
            button_x, 300, button_width, button_height,
            "PLAY", (0, 100, 0), (0, 150, 0)
        )
        
        self.abilities_button = Button(
            button_x, 380, button_width, button_height,
            "ABILITIES", (0, 0, 100), (0, 0, 150)
        )
        
        self.back_button = Button(
            button_x, 650, button_width, button_height,
            "BACK", (100, 100, 100), (150, 150, 150)
        )
        
        self.retry_button = Button(
            button_x, 400, button_width, button_height,
            "RETRY", (100, 0, 0), (150, 0, 0)
        )
        
        self.menu_button = Button(
            button_x, 480, button_width, button_height,
            "MAIN MENU", (100, 100, 100), (150, 150, 150)
        )
        
        # Create ability cards
        card_width = 250
        card_height = 200
        spacing = 30
        start_x = (SCREEN_WIDTH - (card_width * 3 + spacing * 2)) // 2
        
        self.ability_cards = [
            AbilityCard(
                start_x, 200, card_width, card_height,
                "Rapid Fire",
                "Shoot 3x faster but deal 50% damage per shot",
                locked=True
            ),
            AbilityCard(
                start_x + card_width + spacing, 200, card_width, card_height,
                "Shield Boost",
                "Coming soon: Extended shield duration",
                locked=True
            ),
            AbilityCard(
                start_x + (card_width + spacing) * 2, 200, card_width, card_height,
                "Speed Burst",
                "Coming soon: Increased movement speed",
                locked=True
            )
        ]
    
    def unlock_ability(self, ability_name):
        """Unlock an ability"""
        if ability_name not in self.unlocked_abilities:
            self.unlocked_abilities.append(ability_name)
            for card in self.ability_cards:
                if card.ability_name == ability_name:
                    card.locked = False
    
    def draw_main_menu(self, screen):
        """Draw the main menu"""
        # Title
        title_font = pygame.font.Font(None, 80)
        title_text = title_font.render("ARENA SHOOTER", True, CYAN)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        screen.blit(title_text, title_rect)
        
        # Subtitle
        subtitle_font = pygame.font.Font(None, 36)
        subtitle_text = subtitle_font.render("Survive the asteroid waves!", True, WHITE)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 220))
        screen.blit(subtitle_text, subtitle_rect)
        
        # Buttons
        button_font = pygame.font.Font(None, 48)
        self.play_button.draw(screen, button_font)
        self.abilities_button.draw(screen, button_font)
        
        # Selected ability indicator
        if self.selected_ability:
            selected_font = pygame.font.Font(None, 32)
            selected_text = selected_font.render(
                f"Selected: {self.selected_ability}", True, GREEN
            )
            selected_rect = selected_text.get_rect(center=(SCREEN_WIDTH // 2, 500))
            screen.blit(selected_text, selected_rect)
        else:
            hint_font = pygame.font.Font(None, 28)
            hint_text = hint_font.render(
                "No ability selected (default mode)", True, GRAY
            )
            hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, 500))
            screen.blit(hint_text, hint_rect)
    
    def draw_abilities_menu(self, screen):
        """Draw the abilities selection menu"""
        # Title
        title_font = pygame.font.Font(None, 60)
        title_text = title_font.render("SELECT ABILITY", True, CYAN)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 80))
        screen.blit(title_text, title_rect)
        
        # Instructions
        hint_font = pygame.font.Font(None, 24)
        hint_text = hint_font.render(
            "Defeat 3 bosses to unlock abilities | Click to select", True, YELLOW
        )
        hint_rect = hint_text.get_rect(center=(SCREEN_WIDTH // 2, 140))
        screen.blit(hint_text, hint_rect)
        
        # Ability cards
        card_font = pygame.font.Font(None, 32)
        small_font = pygame.font.Font(None, 20)
        for card in self.ability_cards:
            card.draw(screen, card_font, small_font)
        
        # Back button
        button_font = pygame.font.Font(None, 48)
        self.back_button.draw(screen, button_font)
    
    def draw_game_over(self, screen, score, high_score):
        """Draw game over screen"""
        # Game Over title
        title_font = pygame.font.Font(None, 100)
        title_text = title_font.render("GAME OVER", True, RED)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        screen.blit(title_text, title_rect)
        
        # Score
        score_font = pygame.font.Font(None, 48)
        score_text = score_font.render(f"Score: {score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 270))
        screen.blit(score_text, score_rect)
        
        # High Score
        high_score_text = score_font.render(f"High Score: {high_score}", True, YELLOW)
        high_score_rect = high_score_text.get_rect(center=(SCREEN_WIDTH // 2, 330))
        screen.blit(high_score_text, high_score_rect)
        
        # Buttons
        button_font = pygame.font.Font(None, 48)
        self.retry_button.draw(screen, button_font)
        self.menu_button.draw(screen, button_font)
    
    def handle_click(self, mouse_pos):
        """Handle mouse click based on current state"""
        if self.state == "main":
            if self.play_button.is_clicked(mouse_pos):
                return "start_game"
            elif self.abilities_button.is_clicked(mouse_pos):
                self.state = "abilities"
        
        elif self.state == "abilities":
            # Check ability card clicks
            for card in self.ability_cards:
                if card.is_clicked(mouse_pos):
                    # Deselect all cards
                    for c in self.ability_cards:
                        c.selected = False
                    # Select clicked card
                    card.selected = True
                    self.selected_ability = card.ability_name
            
            if self.back_button.is_clicked(mouse_pos):
                self.state = "main"
        
        elif self.state == "game_over":
            if self.retry_button.is_clicked(mouse_pos):
                return "start_game"
            elif self.menu_button.is_clicked(mouse_pos):
                self.state = "main"
                return "main_menu"
        
        return None
    
    def update_hover(self, mouse_pos):
        """Update hover states"""
        if self.state == "main":
            self.play_button.check_hover(mouse_pos)
            self.abilities_button.check_hover(mouse_pos)
        elif self.state == "abilities":
            for card in self.ability_cards:
                card.check_hover(mouse_pos)
            self.back_button.check_hover(mouse_pos)
        elif self.state == "game_over":
            self.retry_button.check_hover(mouse_pos)
            self.menu_button.check_hover(mouse_pos)

