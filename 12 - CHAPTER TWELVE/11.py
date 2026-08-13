import tkinter as tk
from tkinter import messagebox

# Each set's first number is a power of 2; the birthday = sum of those first numbers
SETS = [
    [ 1,  3,  5,  7,  9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31],
    [ 2,  3,  6,  7, 10, 11, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31],
    [ 4,  5,  6,  7, 12, 13, 14, 15, 20, 21, 22, 23, 28, 29, 30, 31],
    [ 8,  9, 10, 11, 12, 13, 14, 15, 24, 25, 26, 27, 28, 29, 30, 31],
    [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31],
]


class BirthdayGuesser(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Guess Birthday")
        self.resizable(False, False)

        self.answers = []   # BooleanVar for each set: True = "Yes"

        sets_frame = tk.Frame(self)
        sets_frame.pack(padx=10, pady=8)

        for col, numbers in enumerate(SETS):
            frame = tk.LabelFrame(sets_frame, text=f"Set {col + 1}",
                                  font=('Arial', 10, 'bold'), padx=6, pady=4)
            frame.grid(row=0, column=col, padx=4)

            # Display numbers in a 4×4 grid
            for i, n in enumerate(numbers):
                tk.Label(frame, text=f"{n:2d}", width=3,
                         font=('Courier', 10)).grid(row=i // 4, column=i % 4)

            # Yes / No radio buttons
            var = tk.BooleanVar(value=False)
            self.answers.append(var)
            rb_frame = tk.Frame(frame)
            rb_frame.grid(row=4, column=0, columnspan=4, pady=(6, 0))
            tk.Radiobutton(rb_frame, text="Yes", variable=var,
                           value=True).pack(side='left')
            tk.Radiobutton(rb_frame, text="No", variable=var,
                           value=False).pack(side='left')

        tk.Button(self, text="Guess Birthday", font=('Arial', 11),
                  command=self._guess).pack(pady=8)

    def _guess(self):
        # Birthday = sum of each set's first number where answer is Yes
        day = sum(s[0] for s, v in zip(SETS, self.answers) if v.get())
        messagebox.showinfo("Birthday", f"Your birthday is {day}!")


BirthdayGuesser().mainloop()
