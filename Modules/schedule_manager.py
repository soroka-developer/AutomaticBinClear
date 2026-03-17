import time

from Modules.bin_clear import clear_bin

TIME = 1
is_on = False


def schedule():
    if is_on:
        clear_bin()
        print(f"Recycle. Wait for {TIME} minutes...")
        time.sleep(TIME * 60)
    else:
        return


def change_time(new_time):
    global TIME
    TIME = new_time
    print(f"Time changed to {new_time}")


def set_is_on():
    global is_on
    is_on = not is_on


def get_is_on_status():
    return "Start" if is_on else "Stop"