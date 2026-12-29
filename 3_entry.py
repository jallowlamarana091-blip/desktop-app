# Read what the user types 
import tkinter as tk 
def greet():
    """Greet the person whose name is in the box"""
    name = name_entry.get()
    greeting_label.config(text=f"Hello {name}")

window = tk.Tk()
window.title("Greeter")

window.geometry("400x200")

name_label = tk.Label(window, text="Your name:")
name_label.pack(pady=5)

name_entry = tk.Entry(window)
name_entry.pack()

greet_button = tk.Button(window, text= "Greet me ", command=greet)
greet_button.pack(pady=5)

greeting_label = tk.Label(window, text= "")
greeting_label.pack()
window.mainloop()