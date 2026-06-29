from __future__ import annotations

from racing_game.core import GameState


def render_state(state: GameState) -> str:
    """Render the game state as an ASCII grid.

    Returns exactly track.height rows separated by '\n' with no trailing newline.
    Each row has exactly track.width characters.

    Coordinate system:
      - row 0 corresponds to y=0 (top)
      - column 0 corresponds to x=0 (left)

    Uses '.' for empty cells and 'C' for the car position.
    """
    width = state.track.width
    height = state.track.height

    car_x = state.car.position.x
    car_y = state.car.position.y

    rows: list[str] = []
    for y in range(height):
        row_chars = ["."] * width
        if 0 <= car_x < width and 0 <= car_y < height and y == car_y:
            row_chars[car_x] = "C"
        rows.append("".join(row_chars))

    return "\n".join(rows)
