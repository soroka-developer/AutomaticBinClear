import ctypes
from tkinter import messagebox


def clear_bin():
    SHEmptyRecycleBin = ctypes.windll.shell32.SHEmptyRecycleBinW
    flags = 1 | 2 | 4

    try:
        result = SHEmptyRecycleBin(None, None, flags)
        if result == 0:
            print("Recycle bin cleared!")
    except Exception as e:
        messagebox.showerror("Error", f"Error: {e}")