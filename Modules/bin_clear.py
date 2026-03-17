import ctypes


def clear_bin():
    SHEmptyRecycleBin = ctypes.windll.shell32.SHEmptyRecycleBinW

    flags = 1 | 2 | 4
    try:
        result = SHEmptyRecycleBin(None, None, flags)
        if result == 0:
            print("Recycle bin cleared!")
        else:
            print(f"System return code: {result}")
    except Exception as e:
        print("Error on system function calling:", e)