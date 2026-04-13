import tkinter as tk
from tkinter import messagebox

# Initialize task list
tasks = []

# Function to add a task
def add_task():
    task = entry.get()
    if task:
        tasks.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Input Error", "Please enter a task.")

# Function to delete a selected task
def delete_task():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        task = tasks.pop(index)
        listbox.delete(index)
        messagebox.showinfo("Task Deleted", f"Deleted: {task}")
    else:
        messagebox.showwarning("Selection Error", "Please select a task to delete.")

# Create the main window
app = tk.Tk()
app.title("To-Do List")
app.geometry("400x400")
app.config(bg="#f0f0f0")

# Input field
entry = tk.Entry(app, width=30, font=("Arial", 14))
entry.pack(pady=10)

# Add Task Button
add_btn = tk.Button(app, text="Add Task", width=15, command=add_task, bg="#4caf50", fg="white")
add_btn.pack(pady=5)

# Task Listbox
listbox = tk.Listbox(app, width=40, height=10, font=("Arial", 12))
listbox.pack(pady=10)

# Delete Task Button
del_btn = tk.Button(app, text="Delete Selected Task", width=20, command=delete_task, bg="#f44336", fg="white")
del_btn.pack(pady=5)

# Run the app
app.mainloop()
