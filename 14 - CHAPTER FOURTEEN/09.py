import tkinter as tk
import random

WORDS = [
    "python", "programming", "hangman", "computer", "keyboard",
    "variable", "function", "dictionary", "algorithm", "database",
    "internet", "software", "hardware", "network", "security",
    "framework", "interface", "recursion", "exception", "iteration"
]

MAX_MISSES = 7

class Hangman:
    def __init__(self, root):
        self.root = root
        root.title("Hangman Game")
        root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=280, height=300, bg="white")
        self.canvas.grid(row=0, column=0, padx=10, pady=10)

        right = tk.Frame(root)
        right.grid(row=0, column=1, padx=10, pady=10, sticky="n")

        tk.Label(right, text="Word:", font=("Arial", 11, "bold")).pack(anchor="w")
        self.wordVar = tk.StringVar()
        tk.Label(right, textvariable=self.wordVar, font=("Courier", 20)).pack(anchor="w", pady=(0, 10))

        tk.Label(right, text="Missed letters:", font=("Arial", 11, "bold")).pack(anchor="w")
        self.missedVar = tk.StringVar()
        tk.Label(right, textvariable=self.missedVar, font=("Courier", 16), fg="red").pack(anchor="w", pady=(0, 10))

        self.statusVar = tk.StringVar()
        tk.Label(right, textvariable=self.statusVar, font=("Arial", 11),
                 fg="blue", wraplength=220, justify="left").pack(anchor="w", pady=(0, 10))

        tk.Label(right, text="Press a letter key to guess.\nPress Enter to start a new game.",
                 font=("Arial", 9), fg="gray").pack(anchor="w")

        root.bind("<Key>", self.onKey)
        self.newGame()

    def newGame(self):
        self.word = random.choice(WORDS)
        self.guessed = set()
        self.misses = 0
        self.gameOver = False
        self.statusVar.set("")
        self.updateDisplay()
        self.drawGallows()

    def drawGallows(self):
        self.canvas.delete("all")
        self.canvas.create_line(20, 270, 180, 270, width=4)       # base
        self.canvas.create_line(60, 270, 60, 20, width=4)         # pole
        self.canvas.create_line(60, 20, 190, 20, width=4)         # beam
        self.canvas.create_line(190, 20, 190, 55, width=3)        # rope

    def drawBodyPart(self, miss):
        c = self.canvas
        if miss == 1:   c.create_oval(170, 55, 210, 95, width=2)                          # head
        elif miss == 2: c.create_line(190, 95, 190, 175, width=2)                         # body
        elif miss == 3: c.create_line(190, 120, 155, 155, width=2)                        # left arm
        elif miss == 4: c.create_line(190, 120, 225, 155, width=2)                        # right arm
        elif miss == 5: c.create_line(190, 175, 155, 230, width=2)                        # left leg
        elif miss == 6: c.create_line(190, 175, 225, 230, width=2)                        # right leg
        elif miss == 7:                                                                    # face: x-eyes + frown
            for dx in [(177, 65, 183, 71), (183, 65, 177, 71),
                       (197, 65, 203, 71), (203, 65, 197, 71)]:
                c.create_line(*dx, width=2)
            c.create_arc(178, 78, 202, 92, start=200, extent=140, style="arc", width=2)

    def updateDisplay(self):
        display = " ".join(ch if ch in self.guessed else "_" for ch in self.word)
        self.wordVar.set(display)
        missed = sorted(ch for ch in self.guessed if ch not in self.word)
        self.missedVar.set(" ".join(missed))

    def onKey(self, event):
        key = event.keysym.lower()

        if key == "return":
            self.newGame()
            return

        if self.gameOver:
            return

        if len(key) == 1 and key.isalpha():
            if key in self.guessed:
                self.statusVar.set(f"'{key}' was already guessed.")
                return
            self.guessed.add(key)
            if key not in self.word:
                self.misses += 1
                self.drawBodyPart(self.misses)
            self.updateDisplay()

            if all(ch in self.guessed for ch in self.word):
                self.statusVar.set(f"You won!\nThe word was '{self.word}'.\nPress Enter to play again.")
                self.gameOver = True
            elif self.misses >= MAX_MISSES:
                self.wordVar.set(" ".join(self.word))
                self.statusVar.set(f"You lost!\nThe word was '{self.word}'.\nPress Enter to play again.")
                self.gameOver = True
            else:
                self.statusVar.set("")

root = tk.Tk()
Hangman(root)
root.mainloop()
