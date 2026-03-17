import tkinter as tk
import threading

from PIL import Image, ImageDraw
import pystray

from Modules.schedule_manager import change_time, start_schedule, stop_schedule


def hide_window(root):
    root.withdraw()

    image = Image.new("RGB", (64, 64), color="red")

    def show_window(icon, item):
        icon.stop()
        root.after(0, root.deiconify)


    def quit_app(icon, item):
        icon.stop()
        root.after(0, root.destroy)

    menu = pystray.Menu(
        pystray.MenuItem("Open", show_window),
        pystray.MenuItem("Exit", quit_app)
    )

    icon = pystray.Icon("test", image, "Bin cleaner", menu=menu)

    threading.Thread(target=icon.run, daemon=True).start()


def create_window(root):
    frame = tk.Frame(root)
    frame.pack(expand=True)

    info_text = tk.Label(frame, text="Enter time(minutes)", font=("Arial", 18))
    info_text.pack()

    time_entry = tk.Entry(frame, width=10, font=("Arial", 18), justify="center")
    time_entry.pack(pady=(0, 20))

    button_change_time = tk.Button(frame, text="Change time", font=("Arial", 12), width=20, height=2, command=lambda: change_time(int(time_entry.get())))
    button_change_time.pack()

    button_start = tk.Button(frame, text="Start", font=("Arial", 12), width=20, height=2, command=lambda: start_schedule(root))
    button_start.pack(pady=10)

    button_stop = tk.Button(frame, text="Stop", font=("Arial", 12), width=20, height=2, command=stop_schedule)
    button_stop.pack(pady=10)

    root.protocol("WM_DELETE_WINDOW", lambda: hide_window(root))

    root.mainloop()