import tkinter as tk
from pynput import mouse
import pyautogui
import threading

def show_ripple(x, y):
    ripple_size = 150
    ripple_radius = ripple_size // 2

    root = tk.Tk()
    root.overrideredirect(True)
    root.wm_attributes("-topmost", True)
    screen_width, screen_height = pyautogui.size()

    ripple_x = max(0, min(x - ripple_radius, screen_width - ripple_size))
    ripple_y = max(0, min(y - ripple_radius, screen_height - ripple_size))
    root.geometry(f"{ripple_size}x{ripple_size}+{ripple_x}+{ripple_y}")

    canvas = tk.Canvas(root, width=ripple_size, height=ripple_size, borderwidth=0, bg='white',highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    center_hole_size = ripple_size // 2
    center_hole_radius = center_hole_size // 2

    for i in range(center_hole_radius, ripple_radius, 15):
        canvas.create_oval(
            ripple_radius - i, ripple_radius - i,
            ripple_radius + i, ripple_radius + i,
            outline="red", width=2
        )
    root.wm_attributes("-transparentcolor", 'white')
    root.after(500, root.destroy)
    root.mainloop()

def on_click(x, y, button, pressed):
    mouse_pos = pyautogui.position()
    if pressed:
        print(f"Mouse clicked at ({x}, {y})")
        threading.Thread(target=show_ripple, args=(x, y)).start()

listener = mouse.Listener(on_click=on_click)
listener.start()

listener.join()
