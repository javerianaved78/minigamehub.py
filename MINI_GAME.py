import random
import tkinter as tk
from tkinter import messagebox

# ===============================
# THEME COLORS
# ===============================

BG = "#0f172a"        
FG = "#F3FAFA"        
BTN = "#8A0251"       
BTN_ALT = "#16a34a"   
BTN_WARN = "#700202"  
BTN_GAME = "#df3806"  
ENTRY_BG = "#1e293b"

FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_TEXT = ("Segoe UI", 12)
FONT_BTN = ("Segoe UI", 11, "bold")

# ===============================
# MAIN WINDOW
# ===============================

root = tk.Tk()
root.title("🎮 Mini Game Hub")
root.geometry("420x450")
root.configure(bg=BG)
root.resizable(False, False)

def clear():
    for widget in root.winfo_children():
        widget.destroy()

def styled_button(text, command, color=BTN):
    return tk.Button(
        root, text=text, command=command,
        bg=color, fg=FG,
        font=FONT_BTN,
        activebackground="#1d4ed8",
        activeforeground=FG,
        width=26, height=2,
        bd=0, cursor="hand2"
    )

# ===============================
# ROCK PAPER SCISSORS
# ===============================

def rock_paper_scissors():
    clear()

    moves = ["rock", "paper", "scissors"]
    counter = {"rock": "paper", "paper": "scissors", "scissors": "rock"}

    tk.Label(root, text="🪨📄✂️ Rock Paper Scissors",
             font=FONT_TITLE, bg=BG, fg=FG).pack(pady=15)

    result = tk.Label(root, text="", font=FONT_TEXT, bg=BG, fg=FG)
    result.pack(pady=10)

    def play(choice):
        ai = random.choice(moves)
        if choice == ai:
            text = f"🤝 Draw!\nAI chose {ai}"
        elif counter[choice] == ai:
            text = f"🤖 AI wins!\nAI chose {ai}"
        else:
            text = f"🎉 You win!\nAI chose {ai}"
        result.config(text=text)

    for m in moves:
        styled_button(m.capitalize(),
                      lambda x=m: play(x),
                      BTN_GAME).pack(pady=5)

    styled_button("⬅ Back to Menu", main_menu, BTN).pack(pady=20)

# ===============================
# NUMBER GUESSING GAME
# ===============================

def number_guess():
    clear()

    secret = random.randint(1, 100)
    attempts = 7

    tk.Label(root, text="🔢 Number Guessing Game",
             font=FONT_TITLE, bg=BG, fg=FG).pack(pady=15)

    info = tk.Label(root,
                    text=f"Guess a number (1–100)\nAttempts left: {attempts}",
                    font=FONT_TEXT, bg=BG, fg=FG)
    info.pack(pady=10)

    entry = tk.Entry(root, bg=ENTRY_BG, fg=FG,
                     insertbackground=FG, font=FONT_TEXT, width=20)
    entry.pack(pady=10)

    def check():
        nonlocal attempts
        try:
            guess = int(entry.get())
        except ValueError:
            messagebox.showerror("Error", "Enter a number")
            return

        if guess == secret:
            messagebox.showinfo("Win", "🎉 Correct! You win!")
            main_menu()
        else:
            attempts -= 1
            if attempts == 0:
                messagebox.showinfo("Game Over", f"💀 Number was {secret}")
                main_menu()
            else:
                hint = "📉 Too low!" if guess < secret else "📈 Too high!"
                info.config(text=f"{hint}\nAttempts left: {attempts}")

        entry.delete(0, tk.END)

    styled_button("Guess", check, BTN_GAME).pack(pady=10)
    styled_button("⬅ Back to Menu", main_menu, BTN).pack(pady=15)

# ===============================
# HANGMAN
# ===============================

def hangman():
    clear()

    words = ["python", "developer", "hangman", "function"]
    word = random.choice(words)
    guessed = set()
    lives = 6

    tk.Label(root, text="🎯 Hangman",
             font=FONT_TITLE, bg=BG, fg=FG).pack(pady=15)

    word_label = tk.Label(root,
                          text="_ " * len(word),
                          font=("Segoe UI", 16),
                          bg=BG, fg=FG)
    word_label.pack(pady=10)

    lives_label = tk.Label(root,
                           text=f"Lives: {lives}",
                           font=FONT_TEXT,
                           bg=BG, fg=FG)
    lives_label.pack(pady=5)

    entry = tk.Entry(root, bg=ENTRY_BG, fg=FG,
                     insertbackground=FG, font=FONT_TEXT, width=5)
    entry.pack(pady=10)

    def update_word():
        return " ".join(c if c in guessed else "_" for c in word)

    def guess():
        nonlocal lives
        letter = entry.get().lower()
        entry.delete(0, tk.END)

        if not letter.isalpha() or len(letter) != 1:
            return

        if letter not in word:
            lives -= 1
            lives_label.config(text=f"Lives: {lives}")
            if lives == 0:
                messagebox.showinfo("Game Over", f"💀 Word was {word}")
                main_menu()
        else:
            guessed.add(letter)
            word_label.config(text=update_word())
            if all(c in guessed for c in word):
                messagebox.showinfo("Win", "🏆 You won!")
                main_menu()

    styled_button("Guess Letter", guess, BTN_GAME).pack(pady=10)
    styled_button("⬅ Back to Menu", main_menu, BTN).pack(pady=15)

# ===============================
# MAIN MENU
# ===============================

def main_menu():
    clear()

    tk.Label(root, text="🎮 MINI GAME HUB",
             font=FONT_TITLE, bg=BG, fg=FG).pack(pady=25)

    styled_button("🪨 Rock Paper Scissors", rock_paper_scissors).pack(pady=6)
    styled_button("🎯 Hangman", hangman).pack(pady=6)
    styled_button("🔢 Number Guessing", number_guess).pack(pady=6)
    styled_button("❌ Exit", root.quit, BTN_WARN).pack(pady=20)

# ===============================
# START APP
# ===============================

main_menu()
root.mainloop()