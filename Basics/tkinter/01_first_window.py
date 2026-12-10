import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.geometry('200x200')


def say_hello():
    print('Hello')


button = tk.Button(root, text='Start', command=say_hello)
button.pack()

label = ttk.Label(root, text='Text')
label.pack()

root.mainloop()
