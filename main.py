# file
import object as obj
import config as cfg
import utils as ut
# modules
import tkinter as tk
import customtkinter as ctk
import time
import json
import random as rn

# відкриття магазинчика
shop_value = ctk.StringVar(value="0")

def open_shop():
    if shop_value.get() == "0":
        obj.shop.place(x=870,y=10)
        shop_value.set("1")
    else:
        obj.shop.place_forget()
        shop_value.set("0")
obj.btn.configure(command=open_shop)

# droper

obj.droper_btn.configure(command=cfg.cash)
cfg.root.mainloop()