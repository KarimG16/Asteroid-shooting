# 🎮 Arena Shooter

An intense top-down arena shooter built with Pygame. Fight waves of enemies, defeat bosses, and survive as long as you can!

## ✨ Features

### 🎯 Gameplay
- **Top-down arena combat** - Enemies attack from all sides
- **Wave system** - Progressively harder waves of enemies
- **Boss battles** - Epic boss fights every 1000 points
- **Power-ups** - Health, rapid fire, and shield
- **Multiple enemy types** - Fast, tank, and boss enemies
- **Particle effects** - Explosions and visual feedback
- **High score tracking** - Beat your personal best

### 🎨 Visual Effects
- Smooth animations
- Particle explosions
- Health bars for enemies
- Pulsing power-ups
- Boss visual effects
- Background grid

### 🎮 Controls

**🖱️ TOUCHPAD MODE (Default - OPTIMIZED for Laptop Touchpads!)**
- **Move Touchpad/Mouse** - Ship follows cursor smoothly (50px dead zone)
- **Left Click OR Right Click** - Shoot (both buttons work!)
- **SPACE** - Toggle auto-shoot (just move, no clicking needed!)
- **M** - Switch to keyboard mode

**Touchpad Features:**
- Large dead zone so ship doesn't follow tiny movements
- Speed scales with distance - move touchpad further = ship moves faster
- Auto-shoot mode perfect for touchpads - just aim and move!
- Right-click shooting for easier touchpad use

**⌨️ KEYBOARD MODE**
- **WASD** or **Arrow Keys** - Move
- **Mouse** - Aim
- **Left Click** - Shoot
- **M** - Toggle to mouse mode

**🎮 General**
- **F** or **F11** - Toggle fullscreen
- **P** or **ESC** - Pause
- **R** - Restart (when game over)

## 🚀 Installation

1. Install Pygame:
   ```bash
   pip install pygame
   ```

2. Run the game:
   ```bash
   python main.py
   ```

## 📦 Project Structure

```
arena-shooter/
├── main.py          # Main game loop and entry point
├── game.py          # Game logic and state management
├── player.py        # Player character class
├── enemy.py         # Enemy classes (Enemy, FastEnemy, TankEnemy, Boss)
├── bullet.py        # Bullet projectiles
├── powerup.py       # Power-up items
├── particle.py      # Particle effects
├── constants.py     # Game constants and settings
└── README.md        # This file
```

## 🎲 Enemy Types

- **🪨 Asteroid** (Gray/Brown) - Basic rocky asteroid, standard speed
- **🔥 Fast Asteroid** (Orange) - Smaller, faster, weaker  
- **💎 Tank Asteroid** (Purple) - Large, slow, very tough
- **👾 Alien Octopus Boss** (Dark Red) - Massive alien with animated tentacles, shoots 8-way patterns!

## 💊 Power-ups

- **Health** (Green +) - Restores 50 health (25% of max health)
- **Rapid Fire** (Yellow R) - 3x fire rate for 5 seconds
- **Shield** (Cyan S) - Invincibility for 5 seconds

## ⚖️ Balanced Health System

- **Player Health**: 200 HP (was 100 - much more survivable!)
- **Asteroid Collision**: 10 damage (5% of health)
- **Boss Bullets**: 10 damage each (5% of health)
- **Health Drops**: Heal 50 HP (25% of max)

You can now take 20 hits before dying, making the game much more forgiving and fun!

## 🎯 Tips

1. **Keep moving** - Standing still is death
2. **Collect power-ups** - They make a huge difference
3. **Prioritize fast enemies** - They're easier to kill but dangerous
4. **Circle strafe bosses** - Don't fight them head-on
5. **Use rapid fire wisely** - Save it for tough situations

## 🔧 Customization

Edit `constants.py` to adjust:
- Player speed and fire rate
- Enemy health and spawn rates
- Bullet damage and speed
- Power-up duration
- Screen size and FPS

## 🎨 Future Enhancements

Potential additions:
- More enemy types
- Additional power-ups (multi-shot, laser, bomb)
- Different weapons
- Sound effects and music
- Leaderboard
- Different arenas/maps
- Achievements

## 🐛 Known Issues

None currently. Report any bugs you find!

## 📝 License

Free to use and modify for personal and educational purposes.

---

**Enjoy the game and good luck surviving!** 🎮🔫
