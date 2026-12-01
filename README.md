# PiratePlatformer

A 2D pirate-themed platformer built with Python and Pygame. Explore the overworld, play through platforming levels, collect coins, avoid enemies, and reach each level’s hat to progress.

## Features

- Six levels connected by an overworld map
- Side-scrolling platform gameplay
- Player movement, jumping, and animated character sprites
- Coins, crates, enemies, and health
- Background music and sound effects
- Tile-based level layouts stored as CSV files

## Requirements

- Python 3
- Pygame

Install Pygame:

```bash

python -m pip install pygame

```
Run the game
From the repository root, run:

Run the game from the Part 3 - Level directory so its relative asset paths resolve correctly.

Controls

Key	Action
Left Arrow	Move left / navigate the overworld
Right Arrow	Move right / navigate the overworld
Space	Jump / enter the selected level

Project layout

Part 3 - Level/ — Main playable game, including the player, levels, overworld, and UI

Part 4 - Overworld/ — Additional game code from the project

Part 2- Unused/ — Earlier code kept for reference

2 - Level/, 3 - Overworld/, 4 - gui/, 5 - fixes/ — Game graphics, level data, audio, and other assets

Level layouts are stored in CSV files under 2 - Level/levels/.
