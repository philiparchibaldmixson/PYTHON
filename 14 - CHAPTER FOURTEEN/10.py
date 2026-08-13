import tkinter as tk
from tkinter import messagebox
import random

STATE_CAPITALS = {
    "Alabama": "Montgomery", "Alaska": "Juneau", "Arizona": "Phoenix",
    "Arkansas": "Little Rock", "California": "Sacramento", "Colorado": "Denver",
    "Connecticut": "Hartford", "Delaware": "Dover", "Florida": "Tallahassee",
    "Georgia": "Atlanta", "Hawaii": "Honolulu", "Idaho": "Boise",
    "Illinois": "Springfield", "Indiana": "Indianapolis", "Iowa": "Des Moines",
    "Kansas": "Topeka", "Kentucky": "Frankfort", "Louisiana": "Baton Rouge",
    "Maine": "Augusta", "Maryland": "Annapolis", "Massachusetts": "Boston",
    "Michigan": "Lansing", "Minnesota": "Saint Paul", "Mississippi": "Jackson",
    "Missouri": "Jefferson City", "Montana": "Helena", "Nebraska": "Lincoln",
    "Nevada": "Carson City", "New Hampshire": "Concord", "New Jersey": "Trenton",
    "New Mexico": "Santa Fe", "New York": "Albany", "North Carolina": "Raleigh",
    "North Dakota": "Bismarck", "Ohio": "Columbus", "Oklahoma": "Oklahoma City",
    "Oregon": "Salem", "Pennsylvania": "Harrisburg", "Rhode Island": "Providence",
    "South Carolina": "Columbia", "South Dakota": "Pierre", "Tennessee": "Nashville",
    "Texas": "Austin", "Utah": "Salt Lake City", "Vermont": "Montpelier",
    "Virginia": "Richmond", "Washington": "Olympia", "West Virginia": "Charleston",
    "Wisconsin": "Madison", "Wyoming": "Cheyenne",
}

class CapitalsQuiz:
    def __init__(self, root):
        self.root = root
        root.title("Guess the Capitals")
        root.resizable(False, False)

        self.states = list(STATE_CAPITALS.keys())
        self.correct = 0
        self.total = 0

        tk.Label(root, text="What is the capital of", font=("Arial", 13)).pack(pady=(20, 4))

        self.stateVar = tk.StringVar()
        tk.Label(root, textvariable=self.stateVar, font=("Arial", 16, "bold")).pack()

        self.answerVar = tk.StringVar()
        self.entry = tk.Entry(root, textvariable=self.answerVar, font=("Arial", 13), width=25)
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", lambda e: self.checkAnswer())

        tk.Button(root, text="Submit", font=("Arial", 11), command=self.checkAnswer).pack()

        self.feedbackVar = tk.StringVar()
        self.feedbackLabel = tk.Label(root, textvariable=self.feedbackVar,
                                      font=("Arial", 11), wraplength=320)
        self.feedbackLabel.pack(pady=8)

        self.scoreVar = tk.StringVar()
        tk.Label(root, textvariable=self.scoreVar, font=("Arial", 10), fg="gray").pack(pady=(0, 20))

        self.nextQuestion()

    def nextQuestion(self):
        self.current = random.choice(self.states)
        self.stateVar.set(self.current + "?")
        self.answerVar.set("")
        self.feedbackVar.set("")
        self.feedbackLabel.config(fg="black")
        self.entry.focus()

    def checkAnswer(self):
        answer = self.answerVar.get().strip()
        if not answer:
            return

        self.total += 1
        correct = STATE_CAPITALS[self.current]

        if answer.lower() == correct.lower():
            self.correct += 1
            self.feedbackVar.set("Correct!")
            self.feedbackLabel.config(fg="green")
        else:
            self.feedbackVar.set(f"Wrong. The capital of {self.current} is {correct}.")
            self.feedbackLabel.config(fg="red")

        self.scoreVar.set(f"Score: {self.correct} / {self.total}")
        self.root.after(1500, self.nextQuestion)

root = tk.Tk()
CapitalsQuiz(root)
root.mainloop()
