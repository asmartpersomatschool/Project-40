#Write a Python program to create an application to take the date of birth (date, month, and year) as input from the user and return the present age using the Python Tkinter library.
import tkinter as tk
from datetime import date
from tkinter import messagebox

def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())
        dob = date(year, month, day)
        today = date.today()

        if dob > today:
            messagebox.showerror("Error", "Date of birth cannot be in the future.")
            return
        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day
        if days < 0:
            months -= 1
            last_month_day = (date(today.year, today.month, 1) - date(today.year, today.month - 1, 1)).days
            days += last_month_day
        
        if months < 0:
            years -= 1
            months += 12
        result_text = f"You are {years} years, {months} months, and {days} days old."
        messagebox.showinfo("Your Age", result_text)
        
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid date (numeric values for day, month, and year).")

def clear_all():
    day_entry.delete(0, tk.END)
    month_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)
app = tk.Tk()
app.title("Age Calculator")
app.geometry("300x200") 
tk.Label(app, text="Enter your date of birth").pack(pady=5)
input_frame = tk.Frame(app)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Day:").pack(side=tk.LEFT)
day_entry = tk.Entry(input_frame, width=5)
day_entry.pack(side=tk.LEFT, padx=5)

tk.Label(input_frame, text="Month:").pack(side=tk.LEFT)
month_entry = tk.Entry(input_frame, width=5)
month_entry.pack(side=tk.LEFT, padx=5)

tk.Label(input_frame, text="Year:").pack(side=tk.LEFT)
year_entry = tk.Entry(input_frame, width=7)
year_entry.pack(side=tk.LEFT, padx=5)

calculate_button = tk.Button(app, text="Calculate Age", command=calculate_age)
calculate_button.pack(pady=5)

clear_button = tk.Button(app, text="Clear", command=clear_all)
clear_button.pack(pady=5)

app.mainloop()
