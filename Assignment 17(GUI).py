import tkinter as tk
from tkinter import ttk



root = tk.Tk()
root.title("GUI Widget Example")
root.geometry("400x300")



label = tk.Label(
    root,
    text="Hello, Tkinter!",
    font=("Arial", 16),
    fg="blue",
)
label.pack(pady=10)


entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.insert(0, "Enter text here...")
entry.pack(pady=10)



def on_button_click():
    label.config(text=f"Hello, {entry.get()}!")


button = tk.Button(
    root,
    text="Click Me!",
    command=on_button_click,
    font=("Arial", 12),
)
button.pack(pady=10)


combo = ttk.Combobox(
    root,
    values=["Option 1", "Option 2", "Option 3"],
    font=("Arial", 12),
)
combo.current(0)
combo.pack(pady=10)


check_var = tk.IntVar()
checkbox = tk.Checkbutton(
    root,
    text="Check me!",
    variable=check_var,
    font=("Arial", 12),
)
checkbox.pack(pady=10)


label.config(fg="green")
entry.config(width=40)


quit_button = tk.Button(
    root,
    text="Quit",
    command=root.quit,
    font=("Arial", 12),
    fg="red",
)
quit_button.pack(pady=20)


root.mainloop()