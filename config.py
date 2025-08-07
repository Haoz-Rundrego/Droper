import json
# modules
import tkinter as tk
import customtkinter as ctk
import time
import random as rn

ctk.set_appearance_mode("Dark")  
ctk.set_default_color_theme("blue")  
# root
def config():
    global root
    root = ctk.CTk()    
    root.title("Droper")
    root.geometry("1280x720")
config()
# read and save JSON
def load(filename = "data.json"):
    with open (filename,"r",encoding="utf-8") as loader:
        return json.load(loader)
def save(filename):
    with open("stats.json", "w", encoding="utf-8") as f:
        json.dump(filename, f, indent=2, ensure_ascii=False)

stats = load("stats.json")

# функція для додавання грошей
def cash():
    stats[0]["fps_count"] +=1
    save(stats)
    print(stats[0]["fps_count"])

running = True
on_sec = 0
def tick_rate():
    global on_sec, running
    if running == True and on_sec <= 30:
        cash()
        on_sec+=1
        root.after(5000,tick_rate)
tick_rate()