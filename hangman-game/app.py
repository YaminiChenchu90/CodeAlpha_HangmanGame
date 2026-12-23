"""Streamlit web application for the CodeAlpha Hangman Game."""

from __future__ import annotations

import string
import textwrap

import streamlit as st

from game.logic import HangmanGame, MAX_WRONG_GUESSES, WORD_CATEGORIES
from game.visuals import render_hangman_svg

st.set_page_config(
    page_title="Hangman Game | CodeAlpha",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600;700&display=swap');

.stApp {
    background: radial-gradient(circle at top right, #0f172a 0%, #090d16 55%, #05070c 100%);
    color: #e2e8f0;
    font-family: 'Inter', sans-serif;
}

.hero-card {
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.85), rgba(15, 23, 42, 0.92));
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: 18px;
    padding: 1.35rem 1.75rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 12px 32px rgba(2, 6, 23, 0.45);
}

.hero-badge {
    display: inline-block;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #38bdf8;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 999px;
    padding: 0.22rem 0.75rem;
    margin-bottom: 0.55rem;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(1.75rem, 3vw, 2.4rem);
    font-weight: 700;
    color: #f8fafc;
    margin: 0;
    line-height: 1.15;
}

.hero-subtitle {
    color: #94a3b8;
    font-size: 0.95rem;
    margin: 0.4rem 0 0 0;
}

.stat-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: 0.85rem;
    margin-bottom: 1.25rem;
}

.stat-card {
    background: rgba(15, 23, 42, 0.82);
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 14px;
    padding: 0.9rem 1rem;
    text-align: center;
}

.stat-label {
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #94a3b8;
    margin-bottom: 0.25rem;
}

.stat-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.6rem;
    font-weight: 700;
    color: #f8fafc;
}

.panel-card {
    background: rgba(15, 23, 42, 0.78);
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 18px;
    padding: 1.25rem;
    margin-bottom: 1rem;
}

.word-tiles {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.55rem;
    margin: 1rem 0 1.25rem 0;
}

.letter-tile {
    width: 48px;
    height: 58px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.65rem;
    font-weight: 700;
    border-radius: 12px;
    transition: transform 0.15s ease;
}

.tile-revealed {
    background: linear-gradient(145deg, rgba(16, 185, 129, 0.22), rgba(6, 95, 70, 0.28));
    border: 1.5px solid #34d399;
    color: #ecfdf5;
}

.tile-hidden {
    background: rgba(30, 41, 59, 0.85);
    border: 1.5px dashed rgba(148, 163, 184, 0.45);
    color: #64748b;
}

.tile-missed {
    background: rgba(239, 68, 68, 0.18);
    border: 1.5px solid #f87171;
    color: #fecaca;
}

.pill-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    justify-content: center;
    margin-top: 0.6rem;
}

.pill-wrong {
    background: rgba(239, 68, 68, 0.16);
    border: 1px solid rgba(248, 113, 113, 0.45);
    color: #fca5a5;
    border-radius: 999px;
    padding: 0.2rem 0.65rem;
    font-size: 0.82rem;
    font-weight: 600;
}

.pill-neutral {
    background: rgba(51, 65, 85, 0.55);
    border: 1px solid rgba(148, 163, 184, 0.25);
    color: #cbd5e1;
    border-radius: 999px;
    padding: 0.2rem 0.75rem;
    font-size: 0.82rem;
}

.attempts-bar {
    display: flex;
    justify-content: center;
    gap: 0.45rem;
    margin-top: 0.75rem;
}

.life-dot {
    width: 14px;
    height: 14px;
    border-radius: 50%;
}

.life-active {
    background: #38bdf8;
    box-shadow: 0 0 8px rgba(56, 189, 248, 0.65);
}

.life-lost {
    background: rgba(248, 113, 113, 0.3);
    border: 1px solid #f87171;
}

div.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.15s ease;
}
</style>
"""


def init_session_state() -> None:
    """Initialize persistent session state variables on first load."""
    if "category" not in st.session_state:
        st.session_state.category = "All Categories"
    if "game" not in st.session_state:
        st.session_state.game = HangmanGame.new_game(st.session_state.category)
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "wins" not in st.session_state:
        st.session_state.wins = 0
    if "losses" not in st.session_state:
        st.session_state.losses = 0
    if "streak" not in st.session_state:
        st.session_state.streak = 0
    if "feedback" not in st.session_state:
        st.session_state.feedback = (
            "info",
            "Pick a letter below or type one to start guessing!",
        )
    if "celebrated_round" not in st.session_state:
        st.session_state.celebrated_round = False


def start_new_game(category: str | None = None) -> None:
    """Reset the current Hangman round while keeping overall score stats."""
    selected_category = category or st.session_state.category
    st.session_state.category = selected_category
    st.session_state.game = HangmanGame.new_game(selected_category)
    st.session_state.feedback = (
        "info",
        f"New round started ({selected_category}). Good luck!",
    )
    st.session_state.celebrated_round = False


def reset_all_stats() -> None:
    """Reset cumulative score, win/loss counters, and start a fresh round."""
    st.session_state.score = 0
    st.session_state.wins = 0
    st.session_state.losses = 0
    st.session_state.streak = 0
    start_new_game(st.session_state.category)


def handle_guess(letter: str) -> None:
    """Apply a guess to the active game and update score/feedback."""
    game: HangmanGame = st.session_state.game
    result = game.guess_letter(letter)

    if not result.accepted:
        st.session_state.feedback = ("warning", result.message)
        return

    if result.status == "won":
        if not game.score_awarded:
            earned = game.calculate_round_score()
            st.session_state.score += earned
            st.session_state.wins += 1
            st.session_state.streak += 1
            game.score_awarded = True
            st.session_state.feedback = (
                "success",
                f"{result.message} (+{earned} pts)",
            )
    elif result.status == "lost":
        if not game.score_awarded:
            st.session_state.losses += 1
            st.session_state.streak = 0
            game.score_awarded = True
        st.session_state.feedback = ("error", result.message)
    elif result.is_correct:
        st.session_state.feedback = ("success", result.message)
    else:
        st.session_state.feedback = ("warning", result.message)


def render_word_tiles(game: HangmanGame) -> str:
    """Build HTML letter tiles for guessed, hidden, and missed characters."""
    tiles: list[str] = []
    for ch in game.word:
        if ch in game.guessed_letters:
            tiles.append(f'<div class="letter-tile tile-revealed">{ch}</div>')
        elif game.status == "lost":
            tiles.append(f'<div class="letter-tile tile-missed">{ch}</div>')
        else:
            tiles.append('<div class="letter-tile tile-hidden">_</div>')
    return f'<div class="word-tiles">{"".join(tiles)}</div>'


def render_life_dots(remaining: int, total: int = MAX_WRONG_GUESSES) -> str:
    """Build visual attempt dots showing remaining vs used guesses."""
    dots = [
        '<span class="life-dot life-active"></span>'
        if idx < remaining
        else '<span class="life-dot life-lost"></span>'
        for idx in range(total)
    ]
    return f'<div class="attempts-bar">{"".join(dots)}</div>'


def render_sidebar() -> None:
    """Render sidebar controls, category filter, and rules."""
    with st.sidebar:
        st.header("⚙️ Game Controls")
        categories = ["All Categories", *WORD_CATEGORIES.keys()]
        current_idx = (
            categories.index(st.session_state.category)
            if st.session_state.category in categories
            else 0
        )
        chosen_category = st.selectbox(
            "Word Category",
            options=categories,
            index=current_idx,
        )
        if chosen_category != st.session_state.category:
            start_new_game(chosen_category)
            st.rerun()

        col_new, col_reset = st.columns(2)
        with col_new:
            if st.button("🔄 New Game", use_container_width=True, type="primary"):
                start_new_game(chosen_category)
                st.rerun()
        with col_reset:
            if st.button("🧹 Reset Score", use_container_width=True):
                reset_all_stats()
                st.rerun()

        st.divider()
        st.subheader("📜 How to Play")
        st.markdown(
            textwrap.dedent(
                f"""
                - A random word is selected from the chosen category.
                - Guess **one letter at a time** using the on-screen keyboard or input box.
                - Repeated guesses are blocked automatically.
                - You have **{MAX_WRONG_GUESSES} incorrect attempts** before the round ends.
                - Win rounds to earn **100 pts + 20 pts per remaining attempt**!
                """
            )
        )
        st.caption("CodeAlpha Python Programming Internship")


def main() -> None:
    """Render the complete Hangman Game Streamlit interface."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    init_session_state()
    render_sidebar()

    game: HangmanGame = st.session_state.game

    # Hero Header
    st.markdown(
        '<div class="hero-card">'
        '<div class="hero-badge">CodeAlpha Python Internship</div>'
        '<h1 class="hero-title">🎯 Hangman Word Guessing Game</h1>'
        '<p class="hero-subtitle">'
        "Guess the hidden word one letter at a time before all 6 attempts run out."
        "</p></div>",
        unsafe_allow_html=True,
    )

    # Top Score & Attempt Metrics
    st.markdown(
        f'<div class="stat-grid">'
        f'<div class="stat-card"><div class="stat-label">Current Score</div>'
        f'<div class="stat-value">{st.session_state.score}</div></div>'
        f'<div class="stat-card"><div class="stat-label">Remaining Attempts</div>'
        f'<div class="stat-value">{game.remaining_attempts} / {game.max_attempts}</div></div>'
        f'<div class="stat-card"><div class="stat-label">Wins / Losses</div>'
        f'<div class="stat-value">{st.session_state.wins} / {st.session_state.losses}</div></div>'
        f'<div class="stat-card"><div class="stat-label">Win Streak</div>'
        f'<div class="stat-value">{st.session_state.streak} 🔥</div></div>'
        f"</div>",
        unsafe_allow_html=True,
    )

    left_col, right_col = st.columns([1, 1.45], gap="large")

    # Left Column: Visual Hangman Stage & Incorrect Letters
    with left_col:
        svg_markup = render_hangman_svg(game.wrong_guesses, game.status)
        life_dots = render_life_dots(game.remaining_attempts, game.max_attempts)
        wrong_pills = (
            "".join(f'<span class="pill-wrong">{ch}</span>' for ch in game.incorrect_letters)
            if game.incorrect_letters
            else '<span class="pill-neutral">No wrong letters yet</span>'
        )
        st.markdown(
            f'<div class="panel-card">'
            f'<div style="text-align:center;font-weight:600;color:#cbd5e1;margin-bottom:0.5rem;">'
            f"Hangman Stage {game.wrong_guesses} / {game.max_attempts}</div>"
            f"{svg_markup}"
            f"{life_dots}"
            f'<div style="text-align:center;font-size:0.82rem;color:#94a3b8;margin-top:0.85rem;">'
            f"Incorrect Guesses</div>"
            f'<div class="pill-row">{wrong_pills}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )

    # Right Column: Word Display, Feedback, Input & On-Screen Keyboard
    with right_col:
        word_tiles_html = render_word_tiles(game)
        st.markdown(
            f'<div class="panel-card">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;">'
            f'<span class="pill-neutral">Category: <strong>{game.category}</strong></span>'
            f'<span class="pill-neutral">Word Length: <strong>{len(game.word)} letters</strong></span>'
            f"</div>"
            f"{word_tiles_html}"
            f"</div>",
            unsafe_allow_html=True,
        )

        # Status & Result Message
        level, msg = st.session_state.feedback
        if level == "success":
            st.success(msg)
        elif level == "error":
            st.error(msg)
        elif level == "warning":
            st.warning(msg)
        else:
            st.info(msg)

        # End-of-round celebration / New Game CTA
        if game.status == "won":
            if not st.session_state.celebrated_round:
                st.balloons()
                st.session_state.celebrated_round = True
            st.markdown(
                f"### 🎉 You Won! The word was **{game.word}**."
            )
        elif game.status == "lost":
            st.markdown(
                f"### 💀 Game Over! The word was **{game.word}**."
            )

        action_col1, action_col2 = st.columns([1, 1.5], gap="small")
        with action_col1:
            if st.button(
                "🎮 New Game",
                key="main_new_game",
                use_container_width=True,
                type="primary",
            ):
                start_new_game(st.session_state.category)
                st.rerun()
        with action_col2:
            with st.form("letter_input_form", clear_on_submit=True):
                typed_letter = st.text_input(
                    "Type a letter (A-Z)",
                    max_chars=1,
                    placeholder="Type a letter (A-Z) and press Enter",
                    label_visibility="collapsed",
                    disabled=game.status != "playing",
                )
                submitted = st.form_submit_button(
                    "Guess Letter",
                    use_container_width=True,
                    disabled=game.status != "playing",
                )
                if submitted:
                    handle_guess(typed_letter)
                    st.rerun()

        # Interactive On-Screen A-Z Keyboard
        st.markdown("#### ⌨️ Letter Keyboard")
        alphabet = list(string.ascii_uppercase)
        rows = [alphabet[0:9], alphabet[9:18], alphabet[18:26]]

        for row in rows:
            cols = st.columns(len(row))
            for idx, letter in enumerate(row):
                already_guessed = letter in game.guessed_letters
                if already_guessed and letter in game.word:
                    label = f"✓ {letter}"
                elif already_guessed:
                    label = f"✗ {letter}"
                else:
                    label = letter

                with cols[idx]:
                    if st.button(
                        label,
                        key=f"key_{letter}",
                        disabled=already_guessed or game.status != "playing",
                        use_container_width=True,
                    ):
                        handle_guess(letter)
                        st.rerun()


if __name__ == "__main__":
    main()
