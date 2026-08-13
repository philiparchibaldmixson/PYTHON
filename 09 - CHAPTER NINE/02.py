import tkinter as tk
from tkinter import messagebox


class InvestmentCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Investment Value Calculator")
        self.resizable(False, False)

        padding = {"padx": 10, "pady": 6}

        # Labels
        tk.Label(self, text="Investment Amount:").grid(row=0, column=0, sticky="e", **padding)
        tk.Label(self, text="Years:").grid(row=1, column=0, sticky="e", **padding)
        tk.Label(self, text="Annual Interest Rate (%):").grid(row=2, column=0, sticky="e", **padding)
        tk.Label(self, text="Future Value:").grid(row=3, column=0, sticky="e", **padding)

        # Entry fields
        self.investment_var = tk.StringVar()
        self.years_var = tk.StringVar()
        self.rate_var = tk.StringVar()
        self.future_var = tk.StringVar()

        tk.Entry(self, textvariable=self.investment_var, width=20).grid(row=0, column=1, **padding)
        tk.Entry(self, textvariable=self.years_var, width=20).grid(row=1, column=1, **padding)
        tk.Entry(self, textvariable=self.rate_var, width=20).grid(row=2, column=1, **padding)

        future_entry = tk.Entry(self, textvariable=self.future_var, width=20, state="readonly")
        future_entry.grid(row=3, column=1, **padding)

        # Calculate button
        tk.Button(self, text="Calculate", width=12, command=self.calculate).grid(
            row=4, column=0, columnspan=2, pady=10
        )

    def calculate(self):
        try:
            investment = float(self.investment_var.get())
            years = int(self.years_var.get())
            annual_rate = float(self.rate_var.get())

            if investment < 0 or years < 0 or annual_rate < 0:
                messagebox.showerror("Input Error", "All values must be non-negative.")
                return

            monthly_rate = annual_rate / 100 / 12
            future_value = investment * (1 + monthly_rate) ** (years * 12)

            self.future_var.set(f"${future_value:,.2f}")

        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric values.")


if __name__ == "__main__":
    InvestmentCalculator().mainloop()
