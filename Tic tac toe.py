import tkinter as tk
from tkinter import messagebox
import random

# Create window
root = tk.Tk()
root.title("Human vs AI Tic Tac Toe")

# Variables
current_player = "X"   # Human = X
board = [""] * 9
game_over = False

# Winning combinations
winning_combinations = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
    (0, 4, 8), (2, 4, 6)              # Diagonals
]

# Check winner
def check_winner(player):
    for combo in winning_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            buttons[combo[0]].config(bg="lightgreen")
            buttons[combo[1]].config(bg="lightgreen")
            buttons[combo[2]].config(bg="lightgreen")
            return True
    return False

# Check draw
def check_draw():
    return "" not in board

# AI move
def ai_move():
    global game_over

    empty_cells = [i for i in range(9) if board[i] == ""]

    if empty_cells:
        move = random.choice(empty_cells)

        board[move] = "O"
        buttons[move].config(text="O")

        if check_winner("O"):
            messagebox.showinfo("Game Over", "AI Wins!")
            game_over = True
            return

        if check_draw():
            messagebox.showinfo("Game Over", "It's a Draw!")
            game_over = True
            return

        label.config(text="Your Turn (X)")

# Human move
def button_click(index):
    global game_over

    if board[index] == "" and not game_over:
        board[index] = "X"
        buttons[index].config(text="X")

        if check_winner("X"):
            messagebox.showinfo("Game Over", "You Win!")
            game_over = True
            return

        if check_draw():
            messagebox.showinfo("Game Over", "It's a Draw!")
            game_over = True
            return

        label.config(text="AI's Turn (O)")
        root.after(500, ai_move)  # Delay for AI move

# Restart game
def restart_game():
    global board, game_over

    board = [""] * 9
    game_over = False

    for button in buttons:
        button.config(text="", bg="SystemButtonFace")

    label.config(text="Your Turn (X)")

# Create buttons
buttons = []

for i in range(9):
    button = tk.Button(
        root,
        text="",
        font=("Arial", 20),
        width=5,
        height=2,
        command=lambda i=i: button_click(i)
    )
    button.grid(row=i // 3, column=i % 3)
    buttons.append(button)

# Status label
label = tk.Label(root, text="Your Turn (X)", font=("Arial", 16))
label.grid(row=3, column=0, columnspan=3)

# Restart button
restart_btn = tk.Button(root, text="Restart Game", font=("Arial", 14), command=restart_game)
restart_btn.grid(row=4, column=0, columnspan=3, pady=10)

# Run app
root.mainloop()
