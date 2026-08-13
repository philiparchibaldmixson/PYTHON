import tkinter as tk
from tkinter import messagebox

RATE_START = 5.0
RATE_END   = 8.0
RATE_STEP  = 0.125


class LoanCalculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Loan Comparison")
        self.resizable(False, False)

        # ── Input fields ─────────────────────────────────────────────────────
        input_frame = tk.Frame(self)
        input_frame.pack(padx=10, pady=(10, 4), fill="x")

        tk.Label(input_frame, text="Loan Amount ($):").grid(row=0, column=0, sticky="e", padx=4, pady=4)
        tk.Label(input_frame, text="Loan Period (Years):").grid(row=1, column=0, sticky="e", padx=4, pady=4)

        self.amount_var = tk.StringVar()
        self.years_var  = tk.StringVar()

        tk.Entry(input_frame, textvariable=self.amount_var, width=16).grid(row=0, column=1, sticky="w", padx=4)
        tk.Entry(input_frame, textvariable=self.years_var,  width=16).grid(row=1, column=1, sticky="w", padx=4)

        tk.Button(input_frame, text="Show Table", command=self._compute).grid(
            row=0, column=2, rowspan=2, padx=12)

        # ── Output text area ─────────────────────────────────────────────────
        text_frame = tk.Frame(self)
        text_frame.pack(padx=10, pady=(4, 10))

        header = f"{'Interest Rate':>14}  {'Monthly Payment':>16}  {'Total Payment':>14}"
        tk.Label(text_frame, text=header, font=("Courier", 11, "bold")).pack(anchor="w")

        scrollbar = tk.Scrollbar(text_frame, orient="vertical")
        self.text_area = tk.Text(text_frame, width=52, height=26,
                                 font=("Courier", 11), state="disabled",
                                 yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.text_area.yview)
        self.text_area.pack(side="left")
        scrollbar.pack(side="left", fill="y")

    def _compute(self):
        try:
            loan   = float(self.amount_var.get())
            years  = int(self.years_var.get())
            if loan <= 0 or years <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Input Error", "Enter a positive loan amount and integer years.")
            return

        months = years * 12
        lines = []
        rate = RATE_START
        while rate <= RATE_END + 1e-9:
            monthly_rate = rate / 100 / 12
            if monthly_rate == 0:
                monthly_payment = loan / months
            else:
                monthly_payment = (loan * monthly_rate /
                                   (1 - (1 + monthly_rate) ** (-months)))
            total_payment = monthly_payment * months
            lines.append(
                f"{rate:>13.3f}%  ${monthly_payment:>15,.2f}  ${total_payment:>13,.2f}"
            )
            rate = round(rate + RATE_STEP, 10)

        self.text_area.config(state="normal")
        self.text_area.delete("1.0", "end")
        self.text_area.insert("end", "\n".join(lines))
        self.text_area.config(state="disabled")


if __name__ == "__main__":
    LoanCalculator().mainloop()
