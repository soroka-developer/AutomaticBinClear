# Auto Recycle Bin Cleaner

A simple Python desktop application that automatically empties your Windows Recycle Bin at a set interval. The app features a clean GUI and can be minimized to the system tray to run quietly in the background.

## Features
* **Custom Intervals:** Set how often (in minutes) you want the bin to be cleared.
* **System Tray Support:** Closing the main window hides the app in the tray instead of exiting.
* **Background Operation:** Works in the background using `tkinter`'s main loop.
* **Simple Interface:** Easy-to-use "Start", "Stop", and "Change Time" controls.

## Prerequisites
* **Windows OS** (uses `ctypes` for Windows Shell API).
* **Python 3.x**
* **Required Libraries:**
    ```bash
    pip install Pillow pystray
    ```

## Project Structure
* `main.py` — Entry point of the application.
* `GUI/` — Contains the window layout and system tray logic.
* `Modules/` — Core logic for the timer and clearing the bin.

## How to Use
1.  **Launch** the app by running `main.py`.
2.  **Enter the time** in minutes (e.g., `60` for one hour).
3.  Click **"Change time"** to save your preference.
4.  Click **"Start"** to begin the automated cleaning cycle.
5.  **Minimize to Tray:** Click the `X` button on the window. The app will stay active.
    * To restore or exit, right-click the red icon in your system tray.

## Important Note
This application uses the Windows API to empty the bin. Once the bin is cleared, **files cannot be restored** via standard means. Use with caution!