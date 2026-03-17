import tkinter as tk

from GUI.window import create_window


def main():
    root = tk.Tk()
    root.title("Auto recycle bin cleaner")
    root.geometry("320x480")

    create_window(root)


if __name__ == "__main__":
    main()