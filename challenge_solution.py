"""
CodeToAGI — Episode 60 Challenge Solution
Enhanced Tkinter Calculator with Clear button and History

Features added:
- Clear (C) button that resets the display
- History label showing last 5 calculations
- Proper error handling
- Keyboard support (numbers, operators, Enter, Backspace)
"""

import tkinter as tk
from tkinter import messagebox

class Calculator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Calculator - CodeToAGI Ep60 Challenge")
        self.root.geometry("360x520")
        self.root.configure(bg="#0f0f1e")
        self.root.resizable(False, False)

        # Variables
        self.display_var = tk.StringVar(value="0")
        self.history = []  # Store last 5 calculations

        self.setup_ui()
        self.bind_keyboard()

    def setup_ui(self):
        # Main frame
        main_frame = tk.Frame(self.root, bg="#0f0f1e")
        main_frame.pack(padx=10, pady=10, fill="both", expand=True)

        # Display
        display_frame = tk.Frame(main_frame, bg="#1a1a2e")
        display_frame.pack(fill="x", pady=(0, 10))

        self.display = tk.Entry(
            display_frame,
            textvariable=self.display_var,
            font=("Arial", 28, "bold"),
            justify="right",
            bg="#050510",
            fg="#f1fa8c",
            bd=0,
            relief="flat",
            readonlybackground="#050510"
        )
        self.display.pack(fill="x", ipadx=10, ipady=20)

        # History Label
        self.history_label = tk.Label(
            main_frame,
            text="History will appear here...",
            font=("Courier New", 10),
            bg="#0f0f1e",
            fg="#6272a4",
            anchor="w",
            justify="left",
            height=6,
            wraplength=320
        )
        self.history_label.pack(fill="x", pady=(0, 15))

        # Buttons frame
        buttons_frame = tk.Frame(main_frame, bg="#0f0f1e")
        buttons_frame.pack(fill="both", expand=True)

        # Button layout
        buttons = [
            ('C', '#ff5555'), ('(', '#ff79c6'), (')', '#ff79c6'), ('⌫', '#ff79c6'),
            ('7', '#1c1a30'), ('8', '#1c1a30'), ('9', '#1c1a30'), ('/', '#ff79c6'),
            ('4', '#1c1a30'), ('5', '#1c1a30'), ('6', '#1c1a30'), ('*', '#ff79c6'),
            ('1', '#1c1a30'), ('2', '#1c1a30'), ('3', '#1c1a30'), ('-', '#ff79c6'),
            ('0', '#1c1a30'), ('.', '#1c1a30'), ('=', '#50fa7b'), ('+', '#ff79c6'),
        ]

        row = 0
        col = 0
        for (text, color) in buttons:
            if text == '=':
                btn = tk.Button(
                    buttons_frame,
                    text=text,
                    font=("Arial", 18, "bold"),
                    bg=color,
                    fg="white",
                    activebackground="#50fa7b",
                    activeforeground="white",
                    relief="raised",
                    bd=2,
                    command=self.calculate
                )
                btn.grid(row=row, column=col, columnspan=1, sticky="nsew", padx=2, pady=2, ipadx=5, ipady=20)
            elif text == 'C':
                btn = tk.Button(
                    buttons_frame,
                    text=text,
                    font=("Arial", 18, "bold"),
                    bg=color,
                    fg="white",
                    activebackground="#ff5555",
                    relief="raised",
                    bd=2,
                    command=self.clear
                )
                btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2, ipadx=5, ipady=20)
            else:
                cmd = lambda x=text: self.press(x)
                btn = tk.Button(
                    buttons_frame,
                    text=text,
                    font=("Arial", 18, "bold"),
                    bg=color,
                    fg="white",
                    activebackground="#44475a",
                    relief="raised",
                    bd=2,
                    command=cmd
                )
                btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2, ipadx=5, ipady=20)

            if col == 3:
                col = 0
                row += 1
            else:
                col += 1

        # Configure grid weights
        for i in range(5):
            buttons_frame.rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.columnconfigure(i, weight=1)

    def press(self, key):
        """Handle button presses"""
        current = self.display_var.get()
        if current == "0" and key not in "+-*/.":
            self.display_var.set(key)
        elif current in ("Error", "0"):
            self.display_var.set(key)
        else:
            self.display_var.set(current + key)

    def calculate(self):
        """Evaluate the expression"""
        try:
            expression = self.display_var.get().strip()
            if not expression or expression == "0":
                return

            # Replace visual operators
            expr = expression.replace('×', '*').replace('÷', '/').replace('−', '-')

            result = eval(expr)
            result_str = str(result) if result == int(result) else f"{result:.6g}"

            # Add to history
            history_entry = f"{expression} = {result_str}"
            self.history.append(history_entry)
            if len(self.history) > 5:
                self.history.pop(0)

            # Update history display
            self.update_history()

            # Show result
            self.display_var.set(result_str)

        except Exception:
            self.display_var.set("Error")
            self.root.after(1200, lambda: self.display_var.set("0"))

    def clear(self):
        """Clear the display"""
        self.display_var.set("0")

    def update_history(self):
        """Update history label"""
        if not self.history:
            self.history_label.config(text="History will appear here...")
        else:
            history_text = "\n".join(self.history[-5:])
            self.history_label.config(text=history_text)

    def bind_keyboard(self):
        """Keyboard support"""
        self.root.bind('<Return>', lambda e: self.calculate())
        self.root.bind('<KP_Enter>', lambda e: self.calculate())
        self.root.bind('<BackSpace>', lambda e: self.backspace())
        self.root.bind('<Escape>', lambda e: self.clear())

        # Number and operator keys
        for key in '0123456789.+-*/':
            self.root.bind(key, lambda e, k=key: self.press(k))

    def backspace(self):
        """Handle backspace"""
        current = self.display_var.get()
        if current in ("Error", "0"):
            self.display_var.set("0")
        elif len(current) > 1:
            self.display_var.set(current[:-1])
        else:
            self.display_var.set("0")

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    calc = Calculator()
    calc.run()
