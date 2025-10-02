"""
Game constants and configuration
"""

# Screen settings
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)
GRAY = (128, 128, 128)
DARK_RED = (139, 0, 0)

# Player settings
PLAYER_SIZE = 30
PLAYER_SPEED = 5
PLAYER_MAX_HEALTH = 100  # Increased from 100 for more survivability
PLAYER_FIRE_RATE = 250  # milliseconds between shots

# Bullet settings
BULLET_SPEED = 10
BULLET_SIZE = 5
BULLET_DAMAGE = 20

# Enemy settings
ENEMY_SIZE = 25
ENEMY_SPEED = 2
ENEMY_HEALTH = 50
ENEMY_SPAWN_RATE = 2000  # milliseconds

# Boss settings
BOSS_SIZE = 80
BOSS_SPEED = 1.5
BOSS_HEALTH = 500
BOSS_SPAWN_SCORE = 1000  # Score needed to spawn first boss
BOSS_SPAWN_DELAY = 15000  # 15 seconds between bosses

# Power-up settings
POWERUP_SIZE = 20
POWERUP_DURATION = 5000  # milliseconds
POWERUP_SPAWN_RATE = 10000  # milliseconds

# Game settings
MAX_ENEMIES = 15
SCORE_PER_ENEMY = 100
SCORE_PER_BOSS = 500
