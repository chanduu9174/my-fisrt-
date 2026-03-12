import tkinter as tk
from tkinter import colorchooser, filedialog
from PIL import ImageGrab

# ------------------ Global Variables ------------------
current_color = "black"
brush_size = 5
tool = "pencil"   # default tool

# ------------------ Functions ------------------
def paint(event):
    x1, y1 = (event.x - brush_size), (event.y - brush_size)
    x2, y2 = (event.x + brush_size), (event.y + brush_size)
    if tool == "pencil":
        canvas.create_oval(x1, y1, x2, y2, fill=current_color, outline=current_color)
    elif tool == "eraser":
        canvas.create_oval(x1, y1, x2, y2, fill="white", outline="white")

def choose_color():
    global current_color
    color = colorchooser.askcolor()[1]
    if color:
        current_color = color

def change_brush_size(value):
    global brush_size
    brush_size = int(value)

def set_tool(selected_tool):
    global tool
    tool = selected_tool

def save_canvas():
    x = root.winfo_rootx() + canvas.winfo_x()
    y = root.winfo_rooty() + canvas.winfo_y()
    x1 = x + canvas.winfo_width()
    y1 = y + canvas.winfo_height()
    ImageGrab.grab().crop((x, y, x1, y1)).save("drawing.png")
    print("Image saved as drawing.png")

def clear_canvas():
    canvas.delete("all")

# ------------------ GUI Setup ------------------
root = tk.Tk()
root.title("Mini Paint Tool")
root.geometry("1000x700")

# Canvas
canvas = tk.Canvas(root, bg="white", width=900, height=500)
canvas.pack(pady=20)
canvas.bind("<B1-Motion>", paint)

# Toolbar Frame
toolbar = tk.Frame(root)
toolbar.pack()

# Buttons
color_btn = tk.Button(toolbar, text="Choose Color", command=choose_color)
color_btn.grid(row=0, column=0, padx=5)

eraser_btn = tk.Button(toolbar, text="Eraser", command=lambda: set_tool("eraser"))
eraser_btn.grid(row=0, column=1, padx=5)

pencil_btn = tk.Button(toolbar, text="Pencil", command=lambda: set_tool("pencil"))
pencil_btn.grid(row=0, column=2, padx=5)

clear_btn = tk.Button(toolbar, text="Clear", command=clear_canvas)
clear_btn.grid(row=0, column=3, padx=5)

save_btn = tk.Button(toolbar, text="Save", command=save_canvas)
save_btn.grid(row=0, column=4, padx=5)

# Brush Size Slider
size_slider = tk.Scale(toolbar, from_=1, to=20, orient="horizontal", label="Brush Size", command=change_brush_size)
size_slider.set(5)
size_slider.grid(row=0, column=5, padx=5)

root.mainloop()