import tkinter as tk
from tkinter import messagebox

#main window
root = tk.Tk()
root.title("Tic Tac Toe Dark Mode")
root.geometry("700x700")
root.resizable(False, False)
root.configure(bg="#121212")


current_player = "X"
board = [""] * 9

BG = "#121212"
BTN = "#1E1E1E"
TEXT = "#FFFFFF"
ACCENT = "#00ADB5"

#winner check
def check_winner():
    winning = [
        [0,1,2],
        [3,4,5],
        [6,7,8],
        [0,3,6],
        [1,4,7],
        [2,5,8],
        [0,4,8],
        [2,4,6]
    ]

    for combo in winning:
        a, b, c = combo

        if board[a] == board[b] == board[c] != "":
            return board[a]

    if "" not in board:
        return "Draw"

    return None

#button
def button_click(index):
    global current_player

    if board[index] == "":
        board[index] = current_player
        buttons[index]["text"] = current_player

        if current_player == "X":
            buttons[index]["fg"] = "#00FFF5"
        else:
            buttons[index]["fg"] = "#FF4C98"

        winner = check_winner()

        if winner:
            if winner == "Draw":
                messagebox.showinfo("Hasil", "Game Seri!")
            else:
                messagebox.showinfo(
                    "Hasil",
                    f"Pemain {winner} Menang!"
                )

            reset_game()
            return

        current_player = "O" if current_player == "X" else "X"
        status_label.config(text=f"Giliran: {current_player}")

#game reset
def reset_game():
    global current_player, board

    current_player = "X"
    board = [""] * 9

    for button in buttons:
        button.config(text="", fg=TEXT)

    status_label.config(text="Giliran: X")

#tittle
title = tk.Label(
    root,
    text="TIC TAC TOE",
    font=("Arial", 24, "bold"),
    bg=BG,
    fg=ACCENT
)
title.pack(pady=15)

#status
status_label = tk.Label(
    root,
    text="Giliran: X",
    font=("Arial", 16),
    bg=BG,
    fg=TEXT
)
status_label.pack(pady=5)

#board
frame = tk.Frame(root, bg=BG)
frame.pack(pady=15)

buttons = []

for i in range(9):
    button = tk.Button(
        frame,
        text="",
        font=("Arial", 28, "bold"),
        width=5,
        height=2,
        bg=BTN,
        fg=TEXT,
        activebackground="#2A2A2A",
        activeforeground=TEXT,
        bd=0,
        command=lambda i=i: button_click(i)
    )

    button.grid(
        row=i//3,
        column=i%3,
        padx=5,
        pady=5
    )

    buttons.append(button)

#reset button
reset_btn = tk.Button(
    root,
    text="RESET",
    font=("Arial", 16, "bold"),
    bg=ACCENT,
    fg="black",
    bd=0,
    padx=20,
    pady=10,
    command=reset_game
)

reset_btn.pack(pady=20)

#run
root.mainloop()