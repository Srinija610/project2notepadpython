from tkinter.filedialog import *
import tkinter as tk

canvas = tk.Tk()
canvas.geometry("400x600")
canvas.title("Notepad")
canvas.config(bg = "white")

b1 =tk. Button(canvas, text="Open", bg = "white")
b1.pack(side=tk.LEFT)

b2 = tk.Button(canvas, text="Save", bg = "white")
b2.pack(side=tk.LEFT)


canvas.mainloop()