import io

from racing_game.cli import run_cli


def test_cli_renders_after_move_and_quits() -> None:
    inp = io.StringIO("d\nq\n")
    out = io.StringIO()

    run_cli(inp, out, width=10, height=6)

    rendered = out.getvalue()
    assert rendered
    assert "C" in rendered
