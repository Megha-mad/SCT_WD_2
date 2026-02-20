import tkinter as tk
from tkinter import ttk

# Variables
seconds = 0
minutes = 0
hours = 0
running = False
timer = None

def update_display():
    h = f"{hours:02d}"
    m = f"{minutes:02d}"
    s = f"{seconds:02d}"
    time_label.config(text=f"{h}:{m}:{s}")

def start():
    global running
    if not running:
        running = True
        run_timer()

def run_timer():
    global seconds, minutes, hours, timer
    if running:
        seconds += 1

        if seconds == 60:
            seconds = 0
            minutes += 1
        if minutes == 60:
            minutes = 0
            hours += 1

        update_display()
        timer = root.after(1000, run_timer)

def pause():
    global running
    running = False
    if timer:
        root.after_cancel(timer)

def reset():
    global running, seconds, minutes, hours
    pause()
    seconds = 0
    minutes = 0
    hours = 0
    update_display()
    lap_list.delete(0, tk.END)

def lap():
    if running:
        lap_time = time_label.cget("text")
        lap_list.insert(tk.END, lap_time)

# GUI
root = tk.Tk()
root.title("Stopwatch App")
root.geometry("350x420")
root.resizable(False, False)

title = tk.Label(root, text="⏱️ Stopwatch", font=("Arial", 20, "bold"))
title.pack(pady=10)

time_label = tk.Label(root, text="00:00:00", font=("Arial", 36, "bold"))
time_label.pack(pady=20)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

start_btn = tk.Button(btn_frame, text="Start", width=8, command=start, bg="green", fg="white")
start_btn.grid(row=0, column=0, padx=5)

pause_btn = tk.Button(btn_frame, text="Pause", width=8, command=pause, bg="orange")
pause_btn.grid(row=0, column=1, padx=5)

reset_btn = tk.Button(btn_frame, text="Reset", width=8, command=reset, bg="red", fg="white")
reset_btn.grid(row=0, column=2, padx=5)

lap_btn = tk.Button(btn_frame, text="Lap", width=8, command=lap, bg="blue", fg="white")
lap_btn.grid(row=1, column=1, pady=10)

lap_label = tk.Label(root, text="Lap Times", font=("Arial", 14, "bold"))
lap_label.pack()

lap_list = tk.Listbox(root, width=20, height=8, font=("Arial", 12))
lap_list.pack(pady=10)

root.mainloop()
