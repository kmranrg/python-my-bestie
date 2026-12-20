"""Guess Me: a number-guessing game with a tkinter window."""
import random
import tkinter as tk


class GuessGame:
    """The rules of the game, without any window."""

    def __init__(self, low: int = 1, high: int = 100) -> None:
        self.low = low
        self.high = high
        self.new_game()

    def new_game(self) -> None:
        self.secret = random.randint(self.low, self.high)
        self.attempts = 0
        self.won = False

    def guess(self, text: str) -> str:
        """Check one guess (as typed) and return a message."""
        if self.won:
            return "You already won! Click Play again."
        try:
            number = int(text)
        except ValueError:
            return "Please type a whole number."
        if not self.low <= number <= self.high:
            return f"Pick a number from {self.low} to {self.high}."
        self.attempts += 1
        if number < self.secret:
            return f"{number} is too small. Try again."
        if number > self.secret:
            return f"{number} is too large. Try again."
        self.won = True
        return (f"Congratulations! {number} is right. "
                f"You took {self.attempts} attempts.")


def main() -> None:
    game = GuessGame()

    root = tk.Tk()
    root.title("GUESS ME")
    root.resizable(False, False)

    tk.Label(root, text="*** GUESS ME ***", font=("Arial", 16)) \
        .grid(row=0, column=0, columnspan=2, pady=8)
    tk.Label(root, text="Guess the number (1-100):") \
        .grid(row=1, column=0, padx=8)

    guess_entry = tk.Entry(root, width=8)
    guess_entry.grid(row=1, column=1, padx=8)
    guess_entry.focus()                 # ready for typing

    message = tk.Label(root, text="Good luck!", width=45)
    message.grid(row=3, column=0, columnspan=2, pady=8)

    def submit(event=None) -> None:
        message.config(text=game.guess(guess_entry.get()))
        guess_entry.delete(0, tk.END)   # empty the box

    def play_again() -> None:
        game.new_game()
        message.config(text="New number chosen. Good luck!")
        guess_entry.delete(0, tk.END)
        guess_entry.focus()

    tk.Button(root, text="Submit", width=10, command=submit) \
        .grid(row=2, column=0, pady=4)
    tk.Button(root, text="Play again", width=10,
              command=play_again).grid(row=2, column=1, pady=4)
    root.bind("<Return>", submit)       # Enter key also submits

    root.mainloop()


if __name__ == "__main__":
    main()
