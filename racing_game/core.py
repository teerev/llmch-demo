from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    x: int
    y: int


@dataclass(frozen=True)
class Car:
    position: Position


@dataclass(frozen=True)
class Track:
    width: int
    height: int


@dataclass(frozen=True)
class GameState:
    car: Car
    track: Track


def apply_input(state: GameState, command: str) -> GameState:
    """Pure input-to-state update.

    Commands are interpreted case-insensitively by first character:
      - 'w': up (y-1)
      - 's': down (y+1)
      - 'a': left (x-1)
      - 'd': right (x+1)

    Any other command returns the same state.
    Movement is clamped to track bounds.
    """
    if not command:
        return state

    c = command.strip()[:1].lower() if command.strip() else ""
    if not c:
        return state

    dx = dy = 0
    if c == "w":
        dy = -1
    elif c == "s":
        dy = 1
    elif c == "a":
        dx = -1
    elif c == "d":
        dx = 1
    else:
        return state

    x = state.car.position.x + dx
    y = state.car.position.y + dy

    # Clamp within bounds [0, width-1] and [0, height-1]
    x = max(0, min(state.track.width - 1, x))
    y = max(0, min(state.track.height - 1, y))

    return GameState(
        car=Car(position=Position(x=x, y=y)),
        track=state.track,
    )
