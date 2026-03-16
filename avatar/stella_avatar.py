import tkinter as tk
from PIL import Image, ImageTk
import math
import random

root = tk.Tk()
root.overrideredirect(True)
root.attributes("-topmost", True)
root.wm_attributes("-transparentcolor", "white")

canvas = tk.Canvas(root, width=320, height=320, bg="white", highlightthickness=0)
canvas.pack()

# Images
idle_img = Image.open("stella_idle_1.png").resize((250, 250))
blink_1_img = Image.open("stella_idle_3.png").resize((250, 250))
blink_2_img = Image.open("stella_idle_4.png").resize((250, 250))

idle_photo = ImageTk.PhotoImage(idle_img)
blink_1_photo = ImageTk.PhotoImage(blink_1_img)
blink_2_photo = ImageTk.PhotoImage(blink_2_img)

base_x = 160
base_y = 160

stella = canvas.create_image(base_x, base_y, image=idle_photo)

blink_counter = 0
next_blink = random.randint(40, 90)
tick = 0

def animate():
    global blink_counter, next_blink, tick

    tick += 1

    # Respiration douce : monte/descend très légèrement
    offset_y = math.sin(tick / 10) * 2
    canvas.coords(stella, base_x, base_y + offset_y)

    # Blink aléatoire
    if blink_counter > 0:
        if blink_counter == 3:
            canvas.itemconfig(stella, image=blink_1_photo)
        elif blink_counter == 2:
            canvas.itemconfig(stella, image=blink_2_photo)
        elif blink_counter == 1:
            canvas.itemconfig(stella, image=idle_photo)

        blink_counter -= 1
    else:
        canvas.itemconfig(stella, image=idle_photo)
        next_blink -= 1
        if next_blink <= 0:
            blink_counter = 3
            next_blink = random.randint(50, 120)

    root.after(60, animate)

def start_move(event):
    root.x = event.x
    root.y = event.y

def move(event):
    dx = event.x - root.x
    dy = event.y - root.y
    x = root.winfo_x() + dx
    y = root.winfo_y() + dy
    root.geometry(f"+{x}+{y}")

canvas.bind("<Button-1>", start_move)
canvas.bind("<B1-Motion>", move)

root.geometry("320x320+500+300")
animate()
root.mainloop()
