import tkinter as tk
import math
import random

# Window
root = tk.Tk()
root.title(" Calculator")
root.geometry("340x500")
root.configure(bg="black")

entry = tk.Entry(root, font=("Arial", 24), bd=8, relief="ridge", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# Functions
def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def equal():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def sin():
    entry.insert(tk.END, "math.sin(")

def cos():
    entry.insert(tk.END, "math.cos(")

def tan():
    entry.insert(tk.END, "math.tan(")

def sqrt():
    entry.insert(tk.END, "math.sqrt(")

def rand():
    entry.insert(tk.END, str(random.randint(1,100)))

def pi():
    entry.insert(tk.END, str(math.pi))


# Button 
class CircleButton(tk.Canvas):
    def __init__(self, parent, text, command, color):
        super().__init__(parent, width=70, height=70, bg="black", highlightthickness=0)

        self.command = command

        self.create_oval(5, 5, 65, 65, fill=color, outline="")

        self.create_text(35, 35, text=text, fill="white", font=("Arial", 14, "bold"))

        self.bind("<Button-1>", lambda event: command())


# Button Layout
frame = tk.Frame(root, bg="black")
frame.pack()

buttons = [
    ('7', click, "gray20"), ('8', click, "gray20"), ('9', click, "gray20"), ('/', click, "orange"),
    ('4', click, "gray20"), ('5', click, "gray20"), ('6', click, "gray20"), ('*', click, "orange"),
    ('1', click, "gray20"), ('2', click, "gray20"), ('3', click, "gray20"), ('-', click, "orange"),
    ('0', click, "gray20"), ('C', clear, "blue"), ('=', equal, "orange"), ('+', click, "orange"),
    ('sin', sin, "gray30"), ('cos', cos, "gray30"), ('tan', tan, "gray30"), ('√', sqrt, "gray30"),
]

row = 0
col = 0

for (text, cmd, color) in buttons:

    if cmd == click:
        button = CircleButton(frame, text, lambda t=text: click(t), color)
    else:
        button = CircleButton(frame, text, cmd, color)

    button.grid(row=row, column=col, padx=6, pady=6)

    col += 1
    if col > 3:
        col = 0
        row += 1

extra = tk.Frame(root, bg="black")
extra.pack(pady=10)

CircleButton(extra, "π", pi, "gray30").grid(row=0, column=0, padx=6)
CircleButton(extra, "rand", rand, "gray30").grid(row=0, column=1, padx=6)

root.mainloop()