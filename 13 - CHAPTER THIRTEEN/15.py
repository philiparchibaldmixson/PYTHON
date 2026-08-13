import tkinter as tk
from tkinter import messagebox

SAMPLE_DATA = [
    {"name": "John Smith",  "street": "100 Main St",  "city": "Savannah", "state": "GA", "zip": "31401"},
    {"name": "Jane Doe",    "street": "200 Oak Ave",  "city": "Atlanta",  "state": "GA", "zip": "30301"},
    {"name": "Bob Johnson", "street": "300 Pine Rd",  "city": "Macon",    "state": "GA", "zip": "31201"},
    {"name": "Alice Brown", "street": "400 Elm Blvd", "city": "Augusta",  "state": "GA", "zip": "30901"},
]


class AddressBook(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Address Book")
        self.resizable(False, False)

        self.records = list(SAMPLE_DATA)
        self.index   = 0

        pad = {"padx": 6, "pady": 4}

        # Form fields
        form = tk.Frame(self, relief="groove", bd=2)
        form.pack(padx=14, pady=(14, 6), fill="x")

        self.vars = {
            "name":   tk.StringVar(),
            "street": tk.StringVar(),
            "city":   tk.StringVar(),
            "state":  tk.StringVar(),
            "zip":    tk.StringVar(),
        }

        fields = [("Name:",   "name"),
                  ("Street:", "street"),
                  ("City:",   "city"),
                  ("State:",  "state"),
                  ("Zip:",    "zip")]

        for row, (label, key) in enumerate(fields):
            tk.Label(form, text=label, width=8, anchor="e").grid(row=row, column=0, **pad)
            tk.Entry(form, textvariable=self.vars[key], width=28).grid(
                row=row, column=1, sticky="w", **pad)

        # Navigation buttons
        nav = tk.Frame(self)
        nav.pack(pady=4)

        tk.Button(nav, text="|<", width=5, command=self._first).pack(side="left", padx=3)
        tk.Button(nav, text="<",  width=5, command=self._prev).pack(side="left",  padx=3)
        tk.Button(nav, text=">",  width=5, command=self._next).pack(side="left",  padx=3)
        tk.Button(nav, text=">|", width=5, command=self._last).pack(side="left",  padx=3)

        # Add / Remove / Update buttons
        action = tk.Frame(self)
        action.pack(pady=(2, 6))

        tk.Button(action, text="Add",    width=8, command=self._add).pack(side="left",    padx=6)
        tk.Button(action, text="Remove", width=8, command=self._remove).pack(side="left", padx=6)
        tk.Button(action, text="Update", width=8, command=self._update).pack(side="left", padx=6)

        # Status label showing current position and total
        self._status_var = tk.StringVar()
        tk.Label(self, textvariable=self._status_var).pack(pady=(0, 10))

        self._show()

    # Display helpers
    def _show(self):
        if not self.records:
            for v in self.vars.values():
                v.set("")
            self._status_var.set("No records")
            return
        rec = self.records[self.index]
        for key, var in self.vars.items():
            var.set(rec.get(key, ""))
        self._status_var.set(f"Record {self.index + 1} of {len(self.records)}")

    def _current_from_fields(self):
        return {k: v.get().strip() for k, v in self.vars.items()}

    # Navigation
    def _first(self):
        self.index = 0
        self._show()

    def _last(self):
        self.index = max(0, len(self.records) - 1)
        self._show()

    def _next(self):
        if self.index < len(self.records) - 1:
            self.index += 1
        self._show()

    def _prev(self):
        if self.index > 0:
            self.index -= 1
        self._show()

    # Add / Remove / Update
    def _add(self):
        rec = self._current_from_fields()
        if not rec["name"]:
            messagebox.showwarning("Add", "Name cannot be empty.")
            return
        self.records.append(rec)
        self.index = len(self.records) - 1
        self._show()

    def _remove(self):
        if not self.records:
            return
        if messagebox.askyesno("Remove", "Remove this record?"):
            self.records.pop(self.index)
            self.index = max(0, self.index - 1)
            self._show()

    def _update(self):
        if not self.records:
            messagebox.showwarning("Update", "No record to update.")
            return
        rec = self._current_from_fields()
        if not rec["name"]:
            messagebox.showwarning("Update", "Name cannot be empty.")
            return
        self.records[self.index] = rec
        messagebox.showinfo("Update", "Record updated.")
        self._show()


if __name__ == "__main__":
    AddressBook().mainloop()
