
import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x400")

        self.expression = ""

     
        vcmd = (root.register(self.only_valid), "%P")

        # Display
        self.display = tk.Entry(
            root,
            font=("Arial", 20),
            bd=10,
            relief=tk.SUNKEN,
            justify="right",
            validate="key",
            validatecommand=vcmd
        )
        self.display.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

        # Buttons
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "+"],
            ["=","C"]
        ]

        for row in buttons:
            frame = tk.Frame(root)
            frame.pack(expand=True, fill="both")

            for btn in row:
                tk.Button(
                    frame,
                    fg="#a25043",
                    bg="#292326",
                    text=btn,
                    font=("Times New Roman", 18),
                    command=lambda b=btn: self.on_click(b)
                ).pack(side="left", expand=True, fill="both")


    def only_valid(self, value):
        allowed = "0123456789+-*/."
        return all(char in allowed for char in value)

    # Button click
    def on_click(self, char):

        if char in "0123456789+-*/.":
            self.expression += char

        elif char == "=":
            try:
                result = str(eval(self.expression))
                self.expression = result
            except:
                self.expression = ""

        elif char == "C":
            self.expression = ""

        # Update display
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)


# Run
if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()