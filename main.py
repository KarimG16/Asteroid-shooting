"""
Arena Shooter - Main Entry Point
A top-down arena shooter with waves of enemies, bosses, and power-ups
"""

import pygame
import sys
from constants import *
from game import Game
from menu import Menu


def main():
    # Initialize Pygame
    pygame.init()
    
    # Start in fullscreen mode
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
    pygame.display.set_caption("Arena Shooter")
    clock = pygame.time.Clock()
    
    # Fullscreen state
    is_fullscreen = True
    
    # Create menu and game
    menu = Menu()
    game = None
    in_game = False
    
    # Game loop
    running = True
    mouse_pressed = False
    auto_shoot = False  # Auto-shoot mode for touchpads
    
    while running:
        dt = clock.tick(FPS) / 1000.0
        mouse_pos = pygame.mouse.get_pos()
        
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if in_game:
                        if game.game_over:
                            in_game = False
                            menu.state = "game_over"
                        else:
                            game.paused = not game.paused
                    else:
                        running = False
                elif event.key == pygame.K_p and in_game:
                    game.paused = not game.paused
                elif event.key == pygame.K_m and in_game:
                    # Toggle between mouse and keyboard controls
                    game.mouse_movement_mode = not game.mouse_movement_mode
                elif event.key == pygame.K_f or event.key == pygame.K_F11:
                    # Toggle fullscreen
                    is_fullscreen = not is_fullscreen
                    if is_fullscreen:
                        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.FULLSCREEN)
                    else:
                        screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
                elif event.key == pygame.K_SPACE and in_game:
                    # Toggle auto-shoot mode (great for touchpads!)
                    auto_shoot = not auto_shoot
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    if not in_game:
                        # Handle menu clicks
                        action = menu.handle_click(mouse_pos)
                        if action == "start_game":
                            game = Game()
                            # Apply selected ability
                            if menu.selected_ability == "Rapid Fire":
                                game.player.activate_rapid_fire()
                                # Make it permanent (remove duration)
                                game.player.rapid_fire_end = float('inf')
                            in_game = True
                            menu.state = "main"  # Reset menu state
                        elif action == "main_menu":
                            menu.state = "main"
                    else:
                        mouse_pressed = True
                elif event.button == 3 and in_game:  # Right click (easier on touchpads)
                    mouse_pressed = True
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1 or event.button == 3:
                    mouse_pressed = False
        
        # Update menu hover states
        if not in_game:
            menu.update_hover(mouse_pos)
        
        # In-game logic
        if in_game:
            # Check if game over
            if game.game_over:
                in_game = False
                menu.state = "game_over"
                mouse_pressed = False
                auto_shoot = False
            else:
                # Auto-shoot in mouse mode (perfect for touchpads!)
                if game.mouse_movement_mode and auto_shoot:
                    mouse_pressed = True
                
                # Update game's auto-shoot status for UI display
                game.auto_shoot_active = auto_shoot
                
                # Get input state
                keys = pygame.key.get_pressed()
                
                # Update game
                game.update(dt, keys, mouse_pos, mouse_pressed)
                
                # Check if abilities should be unlocked
                if game.wave_complete:
                    menu.unlock_ability("Rapid Fire")
                    game.wave_complete = False
        
        # Draw everything
        screen.fill(BLACK)
        
        if in_game:
            game.draw(screen)
        else:
            # Draw space background
            if game:
                # Use game's background if available
                for star in game.stars:
                    pygame.draw.circle(screen, star[2], (int(star[0]), int(star[1])), star[3])
                for cloud in game.nebula_clouds:
                    s = pygame.Surface((cloud[2], cloud[2]), pygame.SRCALPHA)
                    pygame.draw.circle(s, (*cloud[3], 30), (cloud[2]//2, cloud[2]//2), cloud[2]//2)
                    screen.blit(s, (cloud[0] - cloud[2]//2, cloud[1] - cloud[2]//2))
            
            # Draw menu
            if menu.state == "main":
                menu.draw_main_menu(screen)
            elif menu.state == "abilities":
                menu.draw_abilities_menu(screen)
            elif menu.state == "game_over":
                menu.draw_game_over(screen, game.score, game.high_score)
        
        # Update display
        pygame.display.flip()
    
    # Quit
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
