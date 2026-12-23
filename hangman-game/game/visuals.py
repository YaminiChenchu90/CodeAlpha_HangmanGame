"""Visual SVG rendering for Hangman gallows and stick-figure stages."""

from __future__ import annotations

from game.logic import GameStatus, MAX_WRONG_GUESSES


def render_hangman_svg(wrong_guesses: int, status: GameStatus = "playing") -> str:
    """Return an inline SVG depicting the Hangman stage (0 to 6 wrong guesses)."""
    stage = max(0, min(wrong_guesses, MAX_WRONG_GUESSES))

    figure_color = "#f8fafc"
    accent_color = "#38bdf8"
    if status == "won":
        figure_color = "#34d399"
        accent_color = "#34d399"
    elif status == "lost":
        figure_color = "#f87171"
        accent_color = "#f87171"

    parts: list[str] = []

    # Stage 1: Head
    if stage >= 1:
        parts.append(
            f'<circle cx="170" cy="76" r="18" fill="none" stroke="{figure_color}" '
            'stroke-width="4" />'
        )
        if status == "lost":
            # X eyes on loss
            parts.append(
                f'<path d="M161 71 L167 77 M167 71 L161 77 '
                f'M173 71 L179 77 M179 71 L173 77" '
                f'stroke="{figure_color}" stroke-width="2.2" stroke-linecap="round" />'
            )
            parts.append(
                f'<path d="M163 85 Q170 80 177 85" fill="none" '
                f'stroke="{figure_color}" stroke-width="2.2" stroke-linecap="round" />'
            )
        elif status == "won":
            # Happy smile on win
            parts.append(
                f'<circle cx="164" cy="73" r="2" fill="{figure_color}" />'
                f'<circle cx="176" cy="73" r="2" fill="{figure_color}" />'
                f'<path d="M163 81 Q170 87 177 81" fill="none" '
                f'stroke="{figure_color}" stroke-width="2.2" stroke-linecap="round" />'
            )

    # Stage 2: Torso
    if stage >= 2:
        parts.append(
            f'<line x1="170" y1="94" x2="170" y2="146" '
            f'stroke="{figure_color}" stroke-width="4" stroke-linecap="round" />'
        )

    # Stage 3: Left Arm
    if stage >= 3:
        parts.append(
            f'<line x1="170" y1="106" x2="144" y2="128" '
            f'stroke="{figure_color}" stroke-width="4" stroke-linecap="round" />'
        )

    # Stage 4: Right Arm
    if stage >= 4:
        parts.append(
            f'<line x1="170" y1="106" x2="196" y2="128" '
            f'stroke="{figure_color}" stroke-width="4" stroke-linecap="round" />'
        )

    # Stage 5: Left Leg
    if stage >= 5:
        parts.append(
            f'<line x1="170" y1="146" x2="148" y2="180" '
            f'stroke="{figure_color}" stroke-width="4" stroke-linecap="round" />'
        )

    # Stage 6: Right Leg
    if stage >= 6:
        parts.append(
            f'<line x1="170" y1="146" x2="192" y2="180" '
            f'stroke="{figure_color}" stroke-width="4" stroke-linecap="round" />'
        )

    parts_markup = "\n    ".join(parts)

    return f"""<svg viewBox="0 0 240 220" width="100%" style="max-width:260px;height:auto;display:block;margin:0 auto;" role="img" aria-label="Hangman stage {stage} of {MAX_WRONG_GUESSES}">
  <defs>
    <linearGradient id="gallowsGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#64748b" />
      <stop offset="100%" stop-color="#94a3b8" />
    </linearGradient>
  </defs>
  <!-- Base & Gallows -->
  <line x1="28" y1="204" x2="140" y2="204" stroke="url(#gallowsGrad)" stroke-width="6" stroke-linecap="round" />
  <line x1="64" y1="204" x2="64" y2="26" stroke="url(#gallowsGrad)" stroke-width="6" stroke-linecap="round" />
  <line x1="64" y1="26" x2="170" y2="26" stroke="url(#gallowsGrad)" stroke-width="6" stroke-linecap="round" />
  <line x1="64" y1="56" x2="96" y2="26" stroke="url(#gallowsGrad)" stroke-width="4.5" stroke-linecap="round" />
  <line x1="170" y1="26" x2="170" y2="56" stroke="{accent_color}" stroke-width="3.5" stroke-linecap="round" />
  <!-- Hangman Figure -->
  {parts_markup}
</svg>"""
