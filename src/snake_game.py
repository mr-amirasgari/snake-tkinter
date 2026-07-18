"""Classic Snake game implemented with Python and Tkinter."""

from __future__ import annotations

import random
import tkinter as tk
from dataclasses import dataclass
from typing import Final

WINDOW_TITLE: Final = "Snake Game"
GAME_WIDTH: Final = 700
GAME_HEIGHT: Final = 700
CELL_SIZE: Final = 35
INITIAL_SPEED_MS: Final = 140
MIN_SPEED_MS: Final = 60
SPEED_STEP_MS: Final = 4
INITIAL_SNAKE_LENGTH: Final = 3

SNAKE_COLOR: Final = "#33FFE8"
FOOD_COLOR: Final = "#FF4D4D"
BACKGROUND_COLOR: Final = "#111827"
TEXT_COLOR: Final = "#F9FAFB"


@dataclass(frozen=True)
class Position:
    """A coordinate aligned to the game grid."""

    x: int
    y: int


class SnakeGame:
    """Manage the Snake game state, controls, and Tkinter interface."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title(WINDOW_TITLE)
        self.root.resizable(False, False)
        self.root.configure(bg=BACKGROUND_COLOR)

        self.score = 0
        self.direction = "right"
        self.next_direction = "right"
        self.speed_ms = INITIAL_SPEED_MS
        self.running = False
        self.after_id: str | None = None

        # Top toolbar keeps the Restart button visible above the game board.
        toolbar = tk.Frame(root, bg=BACKGROUND_COLOR, padx=12, pady=10)
        toolbar.pack(fill="x")

        self.score_label = tk.Label(
            toolbar,
            text="Score: 0",
            font=("Courier", 22, "bold"),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
        )
        self.score_label.pack(side="left")

        self.restart_button = tk.Button(
            toolbar,
            text="Restart",
            command=self.restart,
            font=("Courier", 13, "bold"),
            fg="#111827",
            bg="#F9FAFB",
            activebackground="#D1D5DB",
            padx=18,
            pady=6,
            cursor="hand2",
        )
        self.restart_button.pack(side="right")

        self.canvas = tk.Canvas(
            root,
            width=GAME_WIDTH,
            height=GAME_HEIGHT,
            bg=BACKGROUND_COLOR,
            highlightthickness=0,
        )
        self.canvas.pack()

        self.snake: list[Position] = []
        self.food = Position(0, 0)

        self._bind_controls()
        self.restart()
        self._center_window()

    def _bind_controls(self) -> None:
        self.root.bind("<Left>", lambda _: self.change_direction("left"))
        self.root.bind("<Right>", lambda _: self.change_direction("right"))
        self.root.bind("<Up>", lambda _: self.change_direction("up"))
        self.root.bind("<Down>", lambda _: self.change_direction("down"))
        self.root.bind("<r>", lambda _: self.restart())
        self.root.bind("<R>", lambda _: self.restart())

    def _center_window(self) -> None:
        self.root.update_idletasks()

        window_width = self.root.winfo_width()
        window_height = self.root.winfo_height()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        x_position = max(0, (screen_width - window_width) // 2)
        y_position = max(0, (screen_height - window_height) // 2)

        self.root.geometry(
            f"{window_width}x{window_height}+{x_position}+{y_position}"
        )

    def restart(self) -> None:
        """Reset the game without restarting the Python process."""

        if self.after_id is not None:
            try:
                self.root.after_cancel(self.after_id)
            except tk.TclError:
                pass
            self.after_id = None

        self.score = 0
        self.direction = "right"
        self.next_direction = "right"
        self.speed_ms = INITIAL_SPEED_MS
        self.running = True

        start_x = (GAME_WIDTH // (2 * CELL_SIZE)) * CELL_SIZE
        start_y = (GAME_HEIGHT // (2 * CELL_SIZE)) * CELL_SIZE

        self.snake = [
            Position(start_x - index * CELL_SIZE, start_y)
            for index in range(INITIAL_SNAKE_LENGTH)
        ]

        self.food = self._generate_food()
        self.score_label.config(text="Score: 0")

        self._draw()
        self._schedule_next_turn()

    def change_direction(self, new_direction: str) -> None:
        """Queue a direction change while preventing instant reversal."""

        opposites = {
            "left": "right",
            "right": "left",
            "up": "down",
            "down": "up",
        }

        if new_direction != opposites[self.direction]:
            self.next_direction = new_direction

    def _schedule_next_turn(self) -> None:
        if self.running:
            self.after_id = self.root.after(self.speed_ms, self._next_turn)

    def _next_turn(self) -> None:
        self.direction = self.next_direction
        new_head = self._calculate_new_head()

        if self._is_collision(new_head):
            self._game_over()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            self.speed_ms = max(MIN_SPEED_MS, self.speed_ms - SPEED_STEP_MS)
            self.score_label.config(text=f"Score: {self.score}")
            self.food = self._generate_food()
        else:
            self.snake.pop()

        self._draw()
        self._schedule_next_turn()

    def _calculate_new_head(self) -> Position:
        head = self.snake[0]
        offsets = {
            "left": (-CELL_SIZE, 0),
            "right": (CELL_SIZE, 0),
            "up": (0, -CELL_SIZE),
            "down": (0, CELL_SIZE),
        }
        dx, dy = offsets[self.direction]
        return Position(head.x + dx, head.y + dy)

    def _is_collision(self, position: Position) -> bool:
        hit_wall = (
            position.x < 0
            or position.x >= GAME_WIDTH
            or position.y < 0
            or position.y >= GAME_HEIGHT
        )
        hit_body = position in self.snake
        return hit_wall or hit_body

    def _generate_food(self) -> Position:
        available_positions = [
            Position(x, y)
            for x in range(0, GAME_WIDTH, CELL_SIZE)
            for y in range(0, GAME_HEIGHT, CELL_SIZE)
            if Position(x, y) not in self.snake
        ]

        if not available_positions:
            self._show_win_message()
            return Position(0, 0)

        return random.choice(available_positions)

    def _draw(self) -> None:
        self.canvas.delete("all")

        for index, segment in enumerate(self.snake):
            color = "#A7F3D0" if index == 0 else SNAKE_COLOR
            self.canvas.create_rectangle(
                segment.x,
                segment.y,
                segment.x + CELL_SIZE,
                segment.y + CELL_SIZE,
                fill=color,
                outline=BACKGROUND_COLOR,
            )

        self.canvas.create_oval(
            self.food.x + 4,
            self.food.y + 4,
            self.food.x + CELL_SIZE - 4,
            self.food.y + CELL_SIZE - 4,
            fill=FOOD_COLOR,
            outline="",
        )

    def _game_over(self) -> None:
        self.running = False
        self.after_id = None

        self.canvas.create_rectangle(
            0,
            0,
            GAME_WIDTH,
            GAME_HEIGHT,
            fill=BACKGROUND_COLOR,
            stipple="gray50",
            outline="",
        )
        self.canvas.create_text(
            GAME_WIDTH / 2,
            GAME_HEIGHT / 2 - 35,
            text="GAME OVER",
            fill=FOOD_COLOR,
            font=("Courier", 46, "bold"),
        )
        self.canvas.create_text(
            GAME_WIDTH / 2,
            GAME_HEIGHT / 2 + 25,
            text=f"Final score: {self.score}",
            fill=TEXT_COLOR,
            font=("Courier", 22, "bold"),
        )
        self.canvas.create_text(
            GAME_WIDTH / 2,
            GAME_HEIGHT / 2 + 70,
            text="Press R or click Restart",
            fill=TEXT_COLOR,
            font=("Courier", 14),
        )

    def _show_win_message(self) -> None:
        self.running = False
        self.canvas.create_text(
            GAME_WIDTH / 2,
            GAME_HEIGHT / 2,
            text="YOU WIN!",
            fill=SNAKE_COLOR,
            font=("Courier", 48, "bold"),
        )


def main() -> None:
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()