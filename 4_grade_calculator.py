# Grade calculator
import tkinter as tk

from Grades import average, letter_grade


def show_grade():
    """Read the mark and show it's letter grade"""
    try:
        mark = int(mark_entry.get())
        if mark < 0 or mark > 100:
            result_label.config(text="A mark goes from 0 to 100")
        else:
            result_label.config(text=f"Grade:{letter_grade(mark)}")
    except ValueError:
        result_label.config(text="Please type a whole number")


window = tk.Tk()
window.title("Grade calculator")
window.geometry("400x200")

mark_label = tk.Label(window, text="mark out of 100")
mark_label.pack(pady=10)

mark_entry = tk.Entry(window, text="", font=("Arial", 18))
mark_entry.pack()

grade_button =  tk.Button(window, text="show grade", command=show_grade)
grade_button.pack()

result_label = tk.Label(window, text="", font=("Arial", 18))
result_label.pack()
window.mainloop()
