from tkinter import *
from datetime import datetime

window = Tk()
window.title("To-Do List")
window.configure(bg="lightblue")
window.geometry("550x600")


heading = Label(
    window,
    text="My To-Do List",
    font=("Arial", 22, "bold"),
    bg="lightblue",
    fg="darkblue"
)
heading.pack(pady=10)


task_entry = Entry(
    window,
    width=40,
    font=("Arial", 12)
)
task_entry.pack(pady=10)


task_list = Listbox(
    window,
    width=40,
    height=10,
    font=("Arial", 12)
)
task_list.pack(pady=10)
def add_task():
    task = task_entry.get()

    if task != "":
        task_list.insert(END, task)
        task_entry.delete(0, END)


add_button = Button(
    window,
    text="Add Task",
    command=add_task,
    width=15,
    font=("Arial", 11, "bold")
)
add_button.pack(pady=5)
def delete_task():
    selected = task_list.curselection()

    if selected:
        task_list.delete(selected)

        save_tasks()


delete_button = Button(
    window,
    text="Delete Task",
    command=delete_task,
    width=15,
    font=("Arial", 11, "bold")
)
delete_button.pack(pady=5)
def clear_tasks():
    task_list.delete(0, END)
    save_tasks()


clear_button = Button(
    window,
    text="Clear All",
    command=clear_tasks,
    width=15
)
clear_button.pack(pady=5)
def save_tasks():
    with open("tasks.txt", "w") as file:
        tasks = task_list.get(0, END)

        for task in tasks:
            file.write(task + "\n")


save_button = Button(
    window,
    text="Save Tasks",
    command=save_tasks,
    width=15
)
save_button.pack(pady=5)
def load_tasks():
    try:
        file = open("tasks.txt", "r")

        for task in file:
            task_list.insert(END, task.strip())

        file.close()

    except FileNotFoundError:
        pass
time_label = Label(
    window,
    font=("Arial", 12),
    bg="lightblue"
)
time_label.pack(pady=10)


def show_time():
    current_time = datetime.now().strftime("%d-%m-%Y  %H:%M:%S")
    time_label.config(text=current_time)
    window.after(1000, show_time)
load_tasks()
show_time()


window.mainloop()