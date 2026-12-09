# AI Tic-Tac-Toe

A browser-based Tic-Tac-Toe game built with Python and Streamlit. Play
against a computer opponent with three difficulty levels and choose
whether you want to play as X or O.

## Features

-   **Three difficulty levels**
    -   **Easy:** The computer chooses an available move randomly.
    -   **Medium:** The computer looks for an immediate win or blocks an
        immediate player win before choosing another move.
    -   **Impossible:** The computer uses the Minimax algorithm to make
        optimal moves.
-   **Choose your symbol:** Play as X or O. The computer automatically
    takes the other symbol.
-   **Scoreboard:** Track match results.
-   **Match history:** Review previous match outcomes.
-   **Streamlit interface:** Play in a web browser on your computer.

## Requirements

-   Python 3.9 or later
-   pip (Python package installer)
-   An internet connection for the initial installation of Streamlit

## Project files

The product package should contain:

``` text
AI_Tic_Tac_Toe/
├── app.py
├── requirements.txt
├── README.md
└── LICENSE.txt
```

`LICENSE.txt` will describe the usage rights and restrictions supplied
with your purchase.

## Installation

1.  Install Python 3.9 or later if it is not already installed.
2.  Extract the project ZIP file to a folder on your computer.
3.  Open a terminal or command prompt in that folder.
4.  (Recommended) Create and activate a virtual environment.

### Windows

``` bash
py -m venv .venv
.venv\Scripts\activate
```

### macOS / Linux

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

5.  Install the required package:

``` bash
python -m pip install -r requirements.txt
```

## Run the game

From the project folder, run:

``` bash
python -m streamlit run app.py
```

Streamlit will show a local address in the terminal, usually:

``` text
http://localhost:8501
```

Open that address in your web browser to play. Keep the terminal window
open while using the game. To stop the app, press `Ctrl+C` in the
terminal.

## How to play

1.  Choose whether you want to play as X or O.
2.  Select Easy, Medium, or Impossible difficulty.
3.  Select a square on the 3 × 3 board to make your move.
4.  The computer will make its move automatically.
5.  Get three of your symbols in a row, column, or diagonal to win.
6.  Start another match or reset the scoreboard using the controls in
    the app.

## Troubleshooting

-   **`streamlit: command not found`:** Activate your virtual
    environment and run `python -m pip install -r requirements.txt`
    again. Then use `python -m streamlit run app.py`.
-   **Port 8501 is already in use:** Stop the other Streamlit process,
    or follow the alternative port shown by Streamlit.
-   **A package is missing:** Check that the virtual environment is
    active and install dependencies using the command above.
-   **The browser page does not open automatically:** Copy the
    `http://localhost:8501` address shown in the terminal and paste it
    into your browser.

## Notes

-   Easy and Medium are designed for more casual play; they do not
    guarantee optimal computer play.
-   Impossible uses Minimax for optimal Tic-Tac-Toe play.
-   This project requires Python and Streamlit to run locally. It is not
    a standalone mobile app.

## Support

For help, contact the seller using the contact details provided on the
product's sales page.
