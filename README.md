# Goblin Hunt

A polished arcade-style shooter built with **Pygame**. Move the archer across the bottom of the screen, shoot incoming goblins, and survive long enough to reach the target score before too many enemies escape.

![Goblin Hunt Demo](demo.gif)

## What changed

This version was refactored to use **Pygame only**.

- Removed the dependency on `graphics2.py`
- Added a cleaner project structure and more readable game logic
- Replaced the old look with a more aesthetic fantasy-style visual theme
- Added start and restart menus
- Improved movement and shooting responsiveness
- Added this README with setup instructions and controls

## Features

- Mouse movement plus keyboard movement (`A / D` or arrow keys)
- Shoot with `SPACE` or left click
- Random goblin spawns with slight horizontal drift
- Score and miss tracking
- Win / lose screens with replay support

## Tech Stack

- Python 3
- Pygame

## Project Structure

```text
Goblin-Hunt/
├── assets/
│   ├── archer.png
│   ├── arrow.png
│   ├── background.png
│   └── goblin.png
├── main.py
├── preview.png
├── README.md
└── requirements.txt
```

## Installation

```bash
pip install -r requirements.txt
python main.py
```

## Controls

- **Move:** Mouse, `A`, `D`, Left Arrow, Right Arrow
- **Shoot:** `SPACE` or Left Click
- **Goal:** Reach **15 points** before **10 goblins** escape

## Why this version is better

The original project worked, but it depended on a custom graphics library. This version is easier to run, easier to maintain, and more aligned with common Python game development tools.

## Author

**Evan Yibole**
