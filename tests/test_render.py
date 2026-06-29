from racing_game.core import Car, GameState, Position, Track
from racing_game.render import render_state


def test_render_dimensions_and_no_trailing_newline():
    state = GameState(
        car=Car(position=Position(x=0, y=0)),
        track=Track(width=4, height=3),
    )
    out = render_state(state)

    # Exactly height rows
    rows = out.split("\n")
    assert len(rows) == 3

    # Each row exactly width characters
    assert all(len(r) == 4 for r in rows)

    # No trailing newline
    assert not out.endswith("\n")


def test_render_places_car_by_row_column_top_left_origin():
    state = GameState(
        car=Car(position=Position(x=2, y=1)),
        track=Track(width=5, height=4),
    )
    out = render_state(state)
    rows = out.split("\n")

    # Car should be at row y=1, column x=2
    assert rows[1][2] == "C"

    # All other cells should be '.'
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if (x, y) == (2, 1):
                assert ch == "C"
            else:
                assert ch == "."
