# 🎯 Hangman Game — CodeAlpha Python Programming Internship

An interactive, modern **Hangman Word Guessing Game** built with **Python** and **Streamlit** for the **CodeAlpha Python Programming Internship**.

## ✨ Features

- **Random Word Selection**: Randomly selects a word from a predefined multi-category word bank (`Python & Tech`, `Animals`, `Countries`, `Space & Nature`, or `All Categories`).
- **Visual Hangman Stages**: Dynamic custom SVG illustration that progressively draws the Hangman across all 6 incorrect attempt stages (plus win/loss expressions).
- **Interactive & Responsive UI**:
  - Clickable on-screen **A–Z Keyboard** with visual status markers (`✓` for hits, `✗` for misses).
  - Quick single-letter **text input form** for keyboard players.
  - Live **letter tile display** showing correctly guessed letters and `_` placeholders.
- **Smart Input Validation**:
  - Accepts one alphabetic letter at a time.
  - Prevents repeated guesses without penalizing remaining attempts.
- **Score & Progress Tracking**:
  - Tracks **Current Score**, **Remaining Attempts (`6 / 6`)**, **Wins / Losses**, and **Win Streak**.
  - **New Game** and **Reset Score** controls available at any time.

## 📁 Project Folder Structure

```text
hangman-game/
├── .vscode/
│   └── settings.json      # VS Code Python interpreter configuration
├── game/
│   ├── __init__.py
│   ├── logic.py           # Core Hangman game rules, word bank & scoring
│   └── visuals.py         # SVG Hangman stage renderer (0-6 wrong guesses)
├── tests/
│   ├── __init__.py
│   └── test_logic.py      # Automated pytest unit tests
├── app.py                 # Streamlit web UI entry point
├── requirements.txt       # Project dependencies
└── README.md              # Documentation & setup instructions
```

## 🛠️ Setup & Execution Instructions

### 1. Navigate to the Project Folder

```bash
cd hangman-game
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Hangman Application

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

### 4. Run Automated Tests

```bash
pytest -v
```
