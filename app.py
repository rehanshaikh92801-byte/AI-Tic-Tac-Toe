```python
import random
import streamlit as st

st.set_page_config(
    page_title="AI Tic-Tac-Toe",
    page_icon="🎮",
    layout="centered"
)

# ---------- CUSTOM DESIGN ----------
st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(circle at 10% 5%, rgba(70, 90, 180, 0.25), transparent 32%),
            radial-gradient(circle at 90% 20%, rgba(0, 180, 170, 0.18), transparent 30%),
            #101525;
        color: #F5F7FF;
    }

    [data-testid="stHeader"] {
        background: rgba(16, 21, 37, 0.75);
    }

    .block-container {
        max-width: 760px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }

    .hero-card {
        padding: 1.5rem 1.4rem;
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 22px;
        background: linear-gradient(135deg, rgba(44,57,96,0.88), rgba(24,34,57,0.92));
        text-align: center;
        box-shadow: 0 12px 35px rgba(0,0,0,0.22);
        margin-bottom: 1.2rem;
    }

    .hero-card h1 {
        color: #FFFFFF;
        font-size: 2.15rem;
        margin: 0 0 0.35rem 0;
        letter-spacing: -1px;
    }

    .hero-card p {
        color: #C7D2F1;
        margin: 0;
        font-size: 1rem;
    }

    .section-label {
        color: #AFC4FF;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        font-size: 0.78rem;
        margin: 0.35rem 0 0.55rem 0;
    }

    [data-testid="stMetric"] {
        background: rgba(255,255,255,0.055);
        border: 1px solid rgba(255,255,255,0.10);
        padding: 0.8rem 0.9rem;
        border-radius: 16px;
    }

    [data-testid="stMetricLabel"] {
        color: #C7D2F1;
    }

    [data-testid="stMetricValue"] {
        color: #FFFFFF;
    }

    div.stButton > button {
        border-radius: 14px;
        border: 1px solid rgba(255,255,255,0.16);
        background: linear-gradient(135deg, #263653, #1B2942);
        color: #FFFFFF;
        font-weight: 700;
        min-height: 3.2rem;
        transition: all 0.15s ease-in-out;
    }

    div.stButton > button:hover {
        border-color: #70D6FF;
        color: #FFFFFF;
        transform: translateY(-1px);
    }

    div.stButton > button:disabled {
        color: #FFFFFF;
        opacity: 0.88;
    }

    .small-note {
        color: #AAB6D3;
        font-size: 0.86rem;
        text-align: center;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- HEADER ----------
st.markdown(
    """
    <div class="hero-card">
        <h1>🎮 AI Tic-Tac-Toe</h1>
        <p>Challenge the computer. Choose your difficulty and make your move.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------- GAME SETTINGS ----------
difficulty = st.selectbox(
    "🤖 Select AI Difficulty",
    ["Easy", "Medium", "Impossible"],
    help=(
        "Easy: random moves. Medium: tries to win or block. "
        "Impossible: uses the Minimax algorithm."
    )
)

difficulty_descriptions = {
    "Easy": "A relaxed game with random AI moves.",
    "Medium": "The AI looks for an immediate win and blocks your immediate winning move.",
    "Impossible": "The AI uses Minimax and should not lose against correct play."
}

st.caption(difficulty_descriptions[difficulty])

player_symbol = st.selectbox(
    "🎭 Choose your symbol",
    ["X", "O"],
    help="Choose whether you play as X or O. The computer will use the other symbol."
)

ai_symbol = "O" if player_symbol == "X" else "X"

# ---------- GAME LOGIC ----------
WINNING_COMBINATIONS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


def check_winner(board):
    for a, b, c in WINNING_COMBINATIONS:
        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]
    return None


def minimax(board, is_maximizing, player_mark, ai_mark):
    winner = check_winner(board)

    if winner == ai_mark:
        return 1

    if winner == player_mark:
        return -1

    if "" not in board:
        return 0

    if is_maximizing:
        best_score = -float("inf")

        for i in range(9):
            if board[i] == "":
                board[i] = ai_mark
                score = minimax(board, False, player_mark, ai_mark)
                board[i] = ""
                best_score = max(score, best_score)

        return best_score

    best_score = float("inf")

    for i in range(9):
        if board[i] == "":
            board[i] = player_mark
            score = minimax(board, True, player_mark, ai_mark)
            board[i] = ""
            best_score = min(score, best_score)

    return best_score


def ai_move(board, selected_difficulty, player_mark, ai_mark):
    available_moves = [
        i for i in range(9) if board[i] == ""
    ]

    if not available_moves:
        return

    if selected_difficulty == "Easy":
        move = random.choice(available_moves)

    elif selected_difficulty == "Medium":
        move = None

        # Take an immediate winning move.
        for i in available_moves:
            board[i] = ai_mark

            if check_winner(board) == ai_mark:
                move = i

            board[i] = ""

            if move is not None:
                break

        # Block the player's immediate winning move.
        if move is None:
            for i in available_moves:
                board[i] = player_mark

                if check_winner(board) == player_mark:
                    move = i

                board[i] = ""

                if move is not None:
                    break

        if move is None:
            move = random.choice(available_moves)

    else:
        best_score = -float("inf")
        move = None

        for i in available_moves:
            board[i] = ai_mark
            score = minimax(board, False, player_mark, ai_mark)
            board[i] = ""

            if score > best_score:
                best_score = score
                move = i

    board[move] = ai_mark


# ---------- SESSION DATA ----------
defaults = {
    "board": [""] * 9,
    "game_over": False,
    "player_score": 0,
    "ai_score": 0,
    "draw_score": 0,
    "history": [],
    "result_recorded": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def finish_game():
    board = st.session_state.board
    winner = check_winner(board)

    if winner == player_symbol:
        result = "Player Won"

    elif winner == ai_symbol:
        result = "AI Won"

    elif "" not in board:
        result = "Draw"

    else:
        return

    if not st.session_state.result_recorded:

        if result == "Player Won":
            st.session_state.player_score += 1

        elif result == "AI Won":
            st.session_state.ai_score += 1

        else:
            st.session_state.draw_score += 1

        st.session_state.history.append(result)
        st.session_state.result_recorded = True

    st.session_state.game_over = True


# ---------- SCOREBOARD ----------
st.markdown(
    '<div class="section-label">🏆 Match scoreboard</div>',
    unsafe_allow_html=True
)

score_col1, score_col2, score_col3 = st.columns(3)

score_col1.metric(
    f"You · {player_symbol}",
    st.session_state.player_score
)

score_col2.metric(
    f"AI · {ai_symbol}",
    st.session_state.ai_score
)

score_col3.metric(
    "Draws",
    st.session_state.draw_score
)


# ---------- GAME STATUS ----------
board = st.session_state.board
winner = check_winner(board)

if winner == player_symbol:
    st.success("🎉 You won this match!")

elif winner == ai_symbol:
    st.error("🤖 The AI won this match. Try again!")

elif "" not in board:
    st.info("🤝 It's a draw!")

elif st.session_state.game_over:
    st.info("Match completed.")

else:
    st.info(f"🟢 Your turn — you are {player_symbol}.")


# ---------- GAME BOARD ----------
st.markdown(
    '<div class="section-label">🎯 Game board</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    for row in range(3):
        cols = st.columns(3)

        for col in range(3):
            index = row * 3 + col
            mark = st.session_state.board[index]
            label = mark if mark else " "

            with cols[col]:

                if st.button(
                    label,
                    key=f"cell_{index}",
                    use_container_width=True,
                    disabled=st.session_state.game_over or mark != ""
                ):

                    st.session_state.board[index] = player_symbol

                    if (
                        check_winner(st.session_state.board) is None
                        and "" in st.session_state.board
                    ):
                        ai_move(
                            st.session_state.board,
                            difficulty,
                            player_symbol,
                            ai_symbol
                        )

                    finish_game()
                    st.rerun()


# ---------- GAME CONTROLS ----------
new_col, reset_col = st.columns(2)

with new_col:

    if st.button("🔄 New Match", use_container_width=True):
        st.session_state.board = [""] * 9
        st.session_state.game_over = False
        st.session_state.result_recorded = False
        st.rerun()


with reset_col:

    if st.button("🧹 Reset Scores", use_container_width=True):
        st.session_state.player_score = 0
        st.session_state.ai_score = 0
        st.session_state.draw_score = 0
        st.session_state.history = []
        st.session_state.board = [""] * 9
        st.session_state.game_over = False
        st.session_state.result_recorded = False
        st.rerun()


# ---------- INSTRUCTIONS AND HISTORY ----------
with st.expander("📘 How to play"):

    st.write(
        """
        - You play as your selected symbol and the computer uses the other symbol.
        - Select a difficulty before making your move.
        - Click any empty square to place your selected symbol.
        - The first player to make a line of three marks wins.
        - If all nine squares are filled without a winner, the match is a draw.
        """
    )


with st.expander("📜 Match history"):

    if st.session_state.history:

        for match_number, result in enumerate(
            reversed(st.session_state.history),
            start=1
        ):

            st.write(
                f"**Match {len(st.session_state.history) - match_number + 1}:** "
                f"{result}"
            )

    else:
        st.write("No completed matches yet. Play your first match!")


st.markdown(
    f'<p class="small-note">AI Engine: {difficulty} Mode · Player: {player_symbol} · Computer: {ai_symbol}</p>',
    unsafe_allow_html=True
)
```
