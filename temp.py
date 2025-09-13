# -*- coding: utf-8 -*-
"""
Created on Sat Sep 13 15:51:10 2025

@author: meetj
"""

import tkinter as tk

#Functions 
def c2f():
    try:
        C = float(entry.get())
        F = C * (9/5) + 32
        result.config(text=f"{C:.1f} °C = {F:.1f} °F")
    except ValueError:
        result.config(text="❌ Enter a valid number")

def f2c():
    try:
        F = float(entry.get())
        C = (F - 32) * (5/9)
        result.config(text=f"{F:.1f} °F = {C:.1f} °C")
    except ValueError:
        result.config(text="❌ Enter a valid number")

def reset():
    entry.delete(0, tk.END)
    result.config(text="Result will appear here...")

#Window setup 
w = tk.Tk()
w.title("Temperature Converter")
w.geometry("500x400")
w.configure(bg="#e8f0f2")

#Title
title = tk.Label(w, text="🌡️ Temperature Converter", 
                 font=("Consolas", 24, "bold"), bg="#e8f0f2", fg="#2c3e50")
title.pack(pady=20)

#Input field
label = tk.Label(w, text="Enter temperature (°C or °F):", 
                 font=("Consolas", 16), bg="#e8f0f2")
label.pack(pady=10)

entry = tk.Entry(w, font=("Consolas", 18), width=10, justify="center")
entry.pack(pady=10)

#Buttons
btn_frame = tk.Frame(w, bg="#e8f0f2")
btn_frame.pack(pady=20)

btn_c2f = tk.Button(btn_frame, text="°C -> °F", font=("Consolas", 16), width=12, command=c2f)
btn_c2f.grid(row=0, column=0, padx=10)

btn_f2c = tk.Button(btn_frame, text="°F -> °C", font=("Consolas", 16), width=12, command=f2c)
btn_f2c.grid(row=0, column=1, padx=10)

btn_reset = tk.Button(btn_frame, text="Reset", font=("Consolas", 16), width=12, command=reset)
btn_reset.grid(row=0, column=2, padx=10)

#Result label
result = tk.Label(w, text="Result will appear here...", 
                  font=("Consolas", 18), bg="#e8f0f2", fg="#34495e")
result.pack(pady=30)

w.mainloop()
