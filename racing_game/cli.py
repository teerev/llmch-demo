from __future__ import annotations

import sys
from typing import TextIO

from racing_game.core import Car, GameState, Position, Track, apply_input
from racing_game.render import render_state


def run_cli(input_stream: TextIO, output_stream: TextIO, width: int = 10, height: int = 6) -> None:
    """Run a simple line-based CLI.

    Initializes a GameState with a Track(width, height) and a Car at Position(0, 0).
    Reads each line from input_stream, takes the first non-empty character lowercased
    as the command. If the command is 'q', stops. Otherwise applies apply_input and
    writes the rendered state plus a trailing '\n' to output_stream.
    """
    state = GameState(car=Car(position=Position(0, 0)), track=Track(width=width, height=height))

    for line in input_stream:
        stripped = line.strip()
        cmd = stripped[:1].lower() if stripped else ""
        if not cmd:
            continue
        if cmd == "q":
            break

        state = apply_input(state, cmd)
        output_stream.write(render_state(state) + "\n")


def main() -> None:
    run_cli(sys.stdin, sys.stdout)
