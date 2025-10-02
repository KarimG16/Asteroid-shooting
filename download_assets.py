"""
Download game assets from the internet
Run this script to download all required images
"""

import urllib.request
import os

def download_file(url, filename):
    """Download a file from URL"""
    try:
        print(f"Downloading {filename}...")
        urllib.request.urlretrieve(url, filename)
        print(f"✓ {filename} downloaded successfully")
        return True
    except Exception as e:
        print(f"✗ Failed to download {filename}: {e}")
        return False

def main():
    # Create assets directory if it doesn't exist
    os.makedirs("assets", exist_ok=True)
    
    print("=" * 50)
    print("DOWNLOADING GAME ASSETS")
    print("=" * 50)
    
    # List of assets to download (using public domain/free images)
    assets = [
        # Su-57 Fighter Jet (from free sources)
        {
            "url": "https://raw.githubusercontent.com/topics/space-shooter/avatar",
            "file": "assets/su57.png",
            "note": "Fighter jet sprite"
        }
    ]
    
    print("\nNOTE: Due to copyright, this script provides placeholders.")
    print("Please manually add these images to the 'assets' folder:")
    print()
    print("1. assets/su57.png - Su-57 fighter jet sprite (top-down view)")
    print("   Search: 'su-57 top view png transparent'")
    print("   Recommended size: 64x64 pixels")
    print()
    print("2. assets/asteroid_angry.png - Asteroid with angry face")
    print("   Search: 'angry asteroid png' or 'geometry dash spike ball'")
    print("   Recommended size: 32x32 pixels")
    print()
    print("3. assets/boss_thorned.png - Geometry Dash Thorned boss")
    print("   Search: 'geometry dash thorned png' or 'geometry dash spike boss'")
    print("   Recommended size: 128x128 pixels")
    print()
    print("=" * 50)
    print("Creating placeholder images...")
    print("=" * 50)
    
    # Create placeholder text files as reminders
    placeholders = [
        ("assets/su57.png", "Add Su-57 fighter jet image here (64x64)"),
        ("assets/asteroid_angry.png", "Add angry asteroid image here (32x32)"),
        ("assets/boss_thorned.png", "Add Thorned boss image here (128x128)")
    ]
    
    for filename, note in placeholders:
        if not os.path.exists(filename):
            # Create a small text file as placeholder
            with open(filename + ".txt", "w") as f:
                f.write(note)
            print(f"Created reminder: {filename}.txt")
    
    print()
    print("✓ Setup complete!")
    print()
    print("Next steps:")
    print("1. Download the images from the sources mentioned above")
    print("2. Save them in the 'assets' folder with the exact names")
    print("3. Run the game - it will use procedural graphics as fallback")

if __name__ == "__main__":
    main()

