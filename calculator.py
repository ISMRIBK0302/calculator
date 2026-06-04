import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("電卓")
        self.root.configure(bg="lightgray")  # 背景色を変更

        self.entry = tk.Entry(root, width=16, font=("Helvetica", 24), borderwidth=2, relief="solid", justify="right")
        self.entry.grid(row=0, column=0, columnspan=4, pady=10)

        self.create_buttons()

    def create_buttons(self):
        button_config = {
            "font": ("Helvetica", 18),
            "width": 5,
            "height": 2,
            "borderwidth": 2,
            "relief": "raised"
        }

        buttons = [
            ("7", 1, 0, "lightblue"), ("8", 1, 1, "lightblue"), ("9", 1, 2, "lightblue"), ("/", 1, 3, "orange"),
            ("4", 2, 0, "lightblue"), ("5", 2, 1, "lightblue"), ("6", 2, 2, "lightblue"), ("*", 2, 3, "orange"),
            ("1", 3, 0, "lightblue"), ("2", 3, 1, "lightblue"), ("3", 3, 2, "lightblue"), ("-", 3, 3, "orange"),
            ("0", 4, 0, "lightblue"), (".", 4, 1, "lightblue"), ("=", 4, 2, "green"), ("+", 4, 3, "orange"),
            ("C", 5, 0, "red"), ("←", 5, 1, "salmon")
        ]

        for (text, row, col, color) in buttons:
            button = tk.Button(self.root, text=text, bg=color, fg="black",
                               command=lambda t=text: self.on_button_click(t), **button_config)
            button.grid(row=row, column=col, padx=5, pady=5)

    def on_button_click(self, char):
        if char == "=":
            try:
                result = eval(self.entry.get())
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            except:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "エラー")
        elif char == "C":
            self.entry.delete(0, tk.END)
        elif char == "←":
            current = self.entry.get()
            self.entry.delete(0, tk.END)
            self.entry.insert(tk.END, current[:-1])
        else:
            self.entry.insert(tk.END, char)

if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
