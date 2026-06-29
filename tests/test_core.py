from racing_game.core import Position, Car, Track, GameState, apply_input


def test_basic_movement_right_from_origin():
    state = GameState(car=Car(Position(0, 0)), track=Track(width=5, height=5))
    new_state = apply_input(state, "d")
    assert new_state.car.position == Position(1, 0)
    # Ensure immutability/purity: original unchanged
    assert state.car.position == Position(0, 0)


def test_clamping_left_and_up_at_origin():
    state = GameState(car=Car(Position(0, 0)), track=Track(width=5, height=5))
    left_state = apply_input(state, "a")
    up_state = apply_input(state, "w")
    assert left_state.car.position == Position(0, 0)
    assert up_state.car.position == Position(0, 0)
