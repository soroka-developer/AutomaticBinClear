import tkinter as tk
from tkinter import messagebox

from Modules.bin_clear import clear_bin

TIME = 1
is_on = False
root_ref = None


def schedule():
    global is_on
    if is_on:
        clear_bin()
        print(f"Recycle. Wait for {TIME} minutes...")
        root_ref.after(TIME * 60000, schedule)


def change_time(new_time):
    global TIME
    TIME = new_time
    messagebox.showinfo(title="Time changed", message=f"Time changed to {new_time}")


def start_schedule(root: tk.Tk):
    global is_on, root_ref
    if not is_on:
        is_on = True
        root_ref = root
        schedule()
        messagebox.showinfo(title="Schedule", message="Schedule started!")


def stop_schedule():
    global is_on
    is_on = False
    schedule()
    print(f"Schedule stopped!")
    messagebox.showinfo(title="Schedule", message="Schedule stopped!")