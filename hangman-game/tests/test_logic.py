"""Automated tests covering Hangman rules, validation, scoring, and visuals."""

from __future__ import annotations

import pytest

from game.logic import (
    DEFAULT_WORDS,
    HangmanGame,
    MAX_WRONG_GUESSES,
    get_words_for_category,
    select_random_word,
)
from game.visuals import render_hangman_svg


def test_predefined_word_list_has_at_least_five_words() -> None:
    assert len(DEFAULT_WORDS) >= 5
    assert all(word.isalpha() and word.isupper() for word in DEFAULT_WORDS)


def test_random_word_selection_from_categories() -> None:
    chosen = select_random_word("All Categories")
    assert chosen in DEFAULT_WORDS

    tech_words = get_words_for_category("Python & Tech")
    assert len(tech_words) >= 5
    assert select_random_word("Python & Tech") in tech_words


def test_masked_word_displays_guessed_and_hidden_letters() -> None:
    game = HangmanGame.new_game(word="PYTHON")
    assert game.masked_word == "_ _ _ _ _ _"

    res = game.guess_letter("p")
    assert res.accepted is True
    assert res.is_correct is True
    assert game.masked_word == "P _ _ _ _ _"
    assert game.remaining_attempts == MAX_WRONG_GUESSES


def test_prevents_repeated_letter_guesses_without_penalty() -> None:
    game = HangmanGame.new_game(word="PYTHON")

    first = game.guess_letter("A")
    assert first.accepted is True
    assert first.is_correct is False
    assert game.remaining_attempts == 5

    repeat_wrong = game.guess_letter("a")
    assert repeat_wrong.accepted is False
    assert "already guessed" in repeat_wrong.message.lower()
    assert game.remaining_attempts == 5

    game.guess_letter("P")
    repeat_correct = game.guess_letter("P")
    assert repeat_correct.accepted is False
    assert game.remaining_attempts == 5


def test_rejects_non_single_alpha_inputs() -> None:
    game = HangmanGame.new_game(word="PYTHON")

    for bad_input in ["", "  ", "AB", "1", "@"]:
        res = game.guess_letter(bad_input)
        assert res.accepted is False
        assert game.wrong_guesses == 0


def test_win_condition_and_score_calculation() -> None:
    game = HangmanGame.new_game(word="CODE")
    for ch in ["C", "O", "D"]:
        res = game.guess_letter(ch)
        assert res.status == "playing"

    final = game.guess_letter("E")
    assert final.accepted is True
    assert final.status == "won"
    assert game.is_won is True
    assert game.masked_word == "C O D E"
    assert game.calculate_round_score() == 100 + (MAX_WRONG_GUESSES * 20)


def test_loss_condition_at_six_wrong_guesses() -> None:
    game = HangmanGame.new_game(word="CODE")
    wrong_letters = ["A", "B", "F", "G", "H", "I"]

    for idx, ch in enumerate(wrong_letters, start=1):
        res = game.guess_letter(ch)
        assert res.accepted is True
        assert res.is_correct is False
        assert game.wrong_guesses == idx
        assert game.remaining_attempts == MAX_WRONG_GUESSES - idx

    assert game.status == "lost"
    assert game.is_lost is True
    assert game.remaining_attempts == 0
    assert game.calculate_round_score() == 0

    after_loss = game.guess_letter("C")
    assert after_loss.accepted is False


def test_new_game_resets_state() -> None:
    game = HangmanGame.new_game(word="CODE")
    game.guess_letter("Z")
    assert game.wrong_guesses == 1

    fresh = HangmanGame.new_game(word="PYTHON")
    assert fresh.wrong_guesses == 0
    assert fresh.guessed_letters == []
    assert fresh.remaining_attempts == MAX_WRONG_GUESSES
    assert fresh.status == "playing"


@pytest.mark.parametrize("stage", range(0, MAX_WRONG_GUESSES + 1))
def test_render_hangman_svg_for_all_stages(stage: int) -> None:
    svg = render_hangman_svg(stage, "playing")
    assert "<svg" in svg
    assert f"Hangman stage {stage} of {MAX_WRONG_GUESSES}" in svg
