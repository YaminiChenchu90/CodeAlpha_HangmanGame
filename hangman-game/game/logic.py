"""Core game logic and word bank for the Hangman Game."""

from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Literal

MAX_WRONG_GUESSES: int = 6

GameStatus = Literal["playing", "won", "lost"]

WORD_CATEGORIES: dict[str, list[str]] = {
    "Python & Tech": [
        "PYTHON",
        "STREAMLIT",
        "ALGORITHM",
        "FUNCTION",
        "VARIABLE",
        "DATABASE",
        "DEVELOPER",
        "DEBUGGING",
    ],
    "Animals": [
        "ELEPHANT",
        "PENGUIN",
        "DOLPHIN",
        "KANGAROO",
        "CHEETAH",
        "FLAMINGO",
    ],
    "Countries": [
        "AUSTRALIA",
        "PORTUGAL",
        "BRAZIL",
        "JAPAN",
        "CANADA",
        "GERMANY",
    ],
    "Space & Nature": [
        "GALAXY",
        "NEBULA",
        "VOLCANO",
        "GLACIER",
        "ECLIPSE",
        "HORIZON",
    ],
}

# Predefined flat list of all available words (at least 5 words required).
DEFAULT_WORDS: list[str] = [
    word for words in WORD_CATEGORIES.values() for word in words
]


def get_words_for_category(category: str = "All Categories") -> list[str]:
    """Return the predefined word list for the requested category."""
    if category == "All Categories" or category not in WORD_CATEGORIES:
        return list(DEFAULT_WORDS)
    return list(WORD_CATEGORIES[category])


def select_random_word(category: str = "All Categories") -> str:
    """Randomly select an uppercase target word from the predefined list."""
    candidates = get_words_for_category(category)
    return random.choice(candidates)


@dataclass(frozen=True)
class GuessResult:
    """Result returned after processing a player's letter guess."""

    accepted: bool
    is_correct: bool
    message: str
    status: GameStatus


@dataclass
class HangmanGame:
    """Stateful Hangman game session supporting single-letter guessing."""

    word: str
    category: str = "All Categories"
    max_attempts: int = MAX_WRONG_GUESSES
    guessed_letters: list[str] = field(default_factory=list)
    wrong_guesses: int = 0
    score_awarded: bool = False

    def __post_init__(self) -> None:
        self.word = self.word.strip().upper()
        if not self.word or not self.word.isalpha():
            raise ValueError("Target word must contain only alphabetic characters.")

    @classmethod
    def new_game(
        cls,
        category: str = "All Categories",
        word: str | None = None,
    ) -> "HangmanGame":
        """Create a fresh Hangman game with a randomly chosen word."""
        chosen_word = word.strip().upper() if word else select_random_word(category)
        return cls(word=chosen_word, category=category)

    @property
    def remaining_attempts(self) -> int:
        """Number of incorrect guesses the player still has left."""
        return max(0, self.max_attempts - self.wrong_guesses)

    @property
    def correct_letters(self) -> list[str]:
        """Letters guessed so far that appear in the target word."""
        return [ch for ch in self.guessed_letters if ch in self.word]

    @property
    def incorrect_letters(self) -> list[str]:
        """Letters guessed so far that do not appear in the target word."""
        return [ch for ch in self.guessed_letters if ch not in self.word]

    @property
    def is_won(self) -> bool:
        """True when every unique letter in the target word has been guessed."""
        return all(ch in self.guessed_letters for ch in self.word)

    @property
    def is_lost(self) -> bool:
        """True when incorrect guesses reach the maximum limit."""
        return self.wrong_guesses >= self.max_attempts and not self.is_won

    @property
    def status(self) -> GameStatus:
        """Current game status: 'playing', 'won', or 'lost'."""
        if self.is_won:
            return "won"
        if self.is_lost:
            return "lost"
        return "playing"

    @property
    def masked_word_tokens(self) -> list[str]:
        """Return each letter or '_' placeholder in word order."""
        return [ch if ch in self.guessed_letters else "_" for ch in self.word]

    @property
    def masked_word(self) -> str:
        """Space-separated display string of guessed letters and '_' blanks."""
        return " ".join(self.masked_word_tokens)

    def calculate_round_score(self) -> int:
        """Calculate points earned when the round is won."""
        if not self.is_won:
            return 0
        return 100 + (self.remaining_attempts * 20)

    def guess_letter(self, raw_letter: str) -> GuessResult:
        """Process a single-letter guess and return the outcome."""
        if self.status != "playing":
            return GuessResult(
                accepted=False,
                is_correct=False,
                message="This round is already over. Start a new game to keep playing!",
                status=self.status,
            )

        letter = raw_letter.strip().upper()
        if len(letter) != 1 or not letter.isalpha():
            return GuessResult(
                accepted=False,
                is_correct=False,
                message="Please enter a single valid letter (A-Z).",
                status=self.status,
            )

        if letter in self.guessed_letters:
            return GuessResult(
                accepted=False,
                is_correct=False,
                message=f"You already guessed '{letter}'. Try a different letter!",
                status=self.status,
            )

        self.guessed_letters.append(letter)

        if letter in self.word:
            if self.is_won:
                return GuessResult(
                    accepted=True,
                    is_correct=True,
                    message=f"Awesome! '{letter}' completed the word '{self.word}'!",
                    status="won",
                )
            return GuessResult(
                accepted=True,
                is_correct=True,
                message=f"Nice guess! '{letter}' is in the word.",
                status="playing",
            )

        self.wrong_guesses += 1
        if self.is_lost:
            return GuessResult(
                accepted=True,
                is_correct=False,
                message=f"Oh no! '{letter}' is not in the word. The word was '{self.word}'.",
                status="lost",
            )
        return GuessResult(
            accepted=True,
            is_correct=False,
            message=(
                f"Sorry, '{letter}' is not in the word. "
                f"{self.remaining_attempts} attempt(s) remaining."
            ),
            status="playing",
        )
