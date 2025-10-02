# Assets Guide

## How to Add Custom Sprites

The game now supports custom PNG images for the player, enemies, and bosses! Follow these steps to add your own sprites:

### 1. Su-57 Fighter Jet (Player)

**File:** `assets/su57.png`  
**Recommended Size:** 64x64 pixels  
**Format:** PNG with transparent background

**Where to find:**
- Search: "su-57 top view png transparent" or "fighter jet top view sprite"
- Free sprite sites: OpenGameArt.org, itch.io, Kenney.nl
- Or create your own in any image editor!

**Tips:**
- The nose of the jet should point **UP** (0° rotation)
- Use transparent background for best results
- Keep it relatively simple and readable at small size

### 2. Angry Asteroid (Enemies)

**File:** `assets/asteroid_angry.png`  
**Recommended Size:** 32x32 to 48x48 pixels  
**Format:** PNG with transparent background

**Where to find:**
- Search: "angry asteroid png", "geometry dash spike ball", or "angry rock sprite"
- Look for Geometry Dash spike/thorn sprites
- Create your own by adding an angry face to a rock/asteroid image

**Tips:**
- Add angry eyes (>_<) and frowning mouth for best effect
- Rocky, jagged edges work great
- Dark colors with red accents recommended

### 3. Thorned Boss (Boss Enemy)

**File:** `assets/boss_thorned.png`  
**Recommended Size:** 128x128 to 160x160 pixels  
**Format:** PNG with transparent background

**Where to find:**
- Search: "geometry dash thorned png", "geometry dash spike boss", or "thorn ball sprite"
- Look for the Geometry Dash "Thorned" boss specifically
- Or create a spiky, menacing ball with thorns/spikes

**Tips:**
- Should be circular with spikes/thorns radiating outward
- Dark purple/red colors work well
- Add an evil face for extra effect
- The sprite will rotate automatically in-game

## Testing Your Sprites

1. Place your PNG files in the `assets/` folder with the exact names above
2. Run the game: `python main.py`
3. If a sprite isn't found, the game will use procedural graphics as a fallback

## Current Status

Right now, the game is using **procedural graphics** (programmatically drawn shapes) as fallbacks. These look good, but custom sprites will look even better!

The procedural fallbacks include:
- ✈️ A sleek fighter jet design (Su-57 inspired)
- 😠 Angry faced asteroids with jagged edges
- 👾 Thorned boss with rotating spikes

## Need Help?

If your sprites aren't showing up:
1. Check the file names match exactly (case-sensitive!)
2. Make sure they're in the `assets/` folder
3. Verify the files are PNG format
4. Try running `python download_assets.py` again to see instructions

## Image Licensing

**Important:** Make sure you have the right to use any images you add to the game!
- Use images from public domain sources
- Use images with Creative Commons licenses (check attribution requirements)
- Create your own sprites
- Use free game asset packs (Kenney.nl, OpenGameArt.org, etc.)

Enjoy customizing your game! 🎮

