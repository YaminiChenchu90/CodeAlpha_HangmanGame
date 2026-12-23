"""End-to-end Streamlit UI tests using AppTest."""

from __future__ import annotations

from pathlib import Path

from streamlit.testing.v1 import AppTest

from game.logic import HangmanGame

APP_PATH = str(Path(__file__).resolve().parent.parent / "app.py")


def test_app_initial_render_and_guess_flow() -> None:
    at = AppTest.from_file(APP_PATH)
    at.run(timeout=10)
    assert not at.exception

    # Force a deterministic word for UI testing
    at.session_state["game"] = HangmanGame.new_game(word="CODE")
    at.run(timeout=10)
    assert not at.exception

    # Click 'C' on the virtual keyboard
    btn_c = next(b for b in at.button if b.key == "key_C")
    btn_c.click().run(timeout=10)
    assert not at.exception
    assert "C" in at.session_state["game"].guessed_letters
    assert at.session_state["game"].masked_word == "C _ _ _"

    # Repeating 'C' via the text input form should warn and not penalize attempts
    at.text_input[0].input("C").run(timeout=10)
    submit_btn = next(b for b in at.button if "Guess" in b.label)
    submit_btn.click().run(timeout=10)
    assert not at.exception
    assert at.session_state["game"].wrong_guesses == 0


def test_app_win_updates_score_and_new_game_resets_round() -> None:
    at = AppTest.from_file(APP_PATH)
    at.run(timeout=10)

    at.session_state["game"] = HangmanGame.new_game(word="AI")
    at.run(timeout=10)

    next(b for b in at.button if b.key == "key_A").click().run(timeout=10)
    next(b for b in at.button if b.key == "key_I").click().run(timeout=10)

    assert not at.exception
    assert at.session_state["game"].status == "won"
    assert at.session_state["score"] == 220
    assert at.session_state["wins"] == 1

    # Click New Game button
    next(b for b in at.button if b.key == "main_new_game").click().run(timeout=10)
    assert not at.exception
    assert at.session_state["game"].status == "playing"
    assert at.session_state["game"].wrong_guesses == 0
    assert at.session_state["score"] == 220
