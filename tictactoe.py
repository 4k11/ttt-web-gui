import tkinter as tk
from tkinter import messagebox


class TicTacToe:
    def __init__(self, master):
        self.master = master
        self.master.title("Tic Tac Toe")
        self.master.resizable(False, False)

        self.current_player = "X"
        self.board = [""] * 9
        self.buttons = []

        self.status_label = tk.Label(
            master,
            text="Player X's turn",
            font=("Arial", 14),
            pady=10,
        )
        self.status_label.grid(row=0, column=0, columnspan=3)

        self.create_board()

        self.reset_button = tk.Button(
            master,
            text="Reset",
            font=("Arial", 12),
            width=10,
            command=self.reset_game,
        )
        self.reset_button.grid(row=4, column=0, columnspan=3, pady=10)

    def create_board(self):
        for index in range(9):
            button = tk.Button(
                self.master,
                text="",
                font=("Arial", 30, "bold"),
                width=4,
                height=2,
                command=lambda index=index: self.on_button_click(index),
            )
            button.grid(row=1 + index // 3, column=index % 3, padx=5, pady=5)
            self.buttons.append(button)

    def on_button_click(self, index):
        if self.board[index] or self.check_winner():
            return

        self.board[index] = self.current_player
        self.buttons[index].config(text=self.current_player)

        if self.check_winner():
            self.status_label.config(text=f"Player {self.current_player} wins!")
            self.highlight_winner()
            messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
            return

        if all(self.board):
            self.status_label.config(text="It's a draw!")
            messagebox.showinfo("Game Over", "It's a draw!")
            return

        self.current_player = "O" if self.current_player == "X" else "X"
        self.status_label.config(text=f"Player {self.current_player}'s turn")

    def check_winner(self):
        winning_positions = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6),
        ]

        for a, b, c in winning_positions:
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                self.winning_line = (a, b, c)
                return True
        return False

    def highlight_winner(self):
        if hasattr(self, "winning_line"):
            for index in self.winning_line:
                self.buttons[index].config(bg="lightgreen")

    def reset_game(self):
        self.current_player = "X"
        self.board = [""] * 9
        self.status_label.config(text="Player X's turn")
        for button in self.buttons:
            button.config(text="", bg="SystemButtonFace")


if __name__ == "__main__":
    root = tk.Tk()
    TicTacToe(root)
    root.mainloop()
