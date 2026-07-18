<div align="center">

# Snake Game with Tkinter

A polished implementation of the classic Snake game using Python and Tkinter.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-4B8BBE?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Playable-2EA44F?style=for-the-badge)

</div>

---

## Overview

This project recreates the classic Snake game with a desktop graphical interface built entirely with Python's standard library.

The snake moves across a fixed grid, grows after eating food, and the game ends when the snake hits a wall or its own body.

## Features

- Arrow-key controls
- Visible score counter
- Restart button
- Restart with the `R` key
- Increasing speed as the score grows
- Random food placement
- Food never appears on the snake
- Wall and self-collision detection
- Centered desktop window
- No third-party dependencies

## Project Structure

```text
snake-tkinter/
├── src/
│   └── snake_game.py
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- Tkinter

Tkinter is included with most standard Python installations.

## Run the Game

Clone the repository:

```bash
git clone https://github.com/mr-amirasgari/snake-tkinter.git
cd snake-tkinter
```

Run:

```bash
python src/snake_game.py
```

## Controls

| Control        | Action     |
| -------------- | ---------- |
| `↑`            | Move up    |
| `↓`            | Move down  |
| `←`            | Move left  |
| `→`            | Move right |
| `R`            | Restart    |
| Restart button | Restart    |

## Game Rules

- Eat the red food to increase your score.
- The snake grows after eating.
- The game becomes faster as the score increases.
- Avoid hitting the walls.
- Avoid colliding with the snake's body.

## Implementation Notes

The game uses:

- A `SnakeGame` class to manage the application state
- A `Position` dataclass for grid coordinates
- Tkinter's `after()` method for the game loop
- Grid-aligned movement
- Dynamic speed adjustment
- Safe in-process restart without relaunching Python

## Possible Improvements

- Add pause and resume
- Add difficulty levels
- Add a high-score system
- Add sound effects
- Add a start screen
- Add selectable board sizes
- Add automated logic tests
- Add packaging as a desktop executable

## Author

**Amir Mohammad Asgari**

[GitHub Profile](https://github.com/mr-amirasgari)