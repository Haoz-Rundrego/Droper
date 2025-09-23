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
        obj.shop_btn_o.place_forget()
        obj.shop_btn_c.place(x=obj.shop_btn_cord[1][0],y=obj.shop_btn_cord[1][1])
        shop_value.set("1")
    else:
        obj.shop.place_forget()
        shop_value.set("0")
        obj.shop_btn_c.place_forget()
        obj.shop_btn_o.place(x=obj.shop_btn_cord[0][0],y=obj.shop_btn_cord[0][1])

obj.shop_btn_o.configure(command=open_shop)
obj.shop_btn_c.configure(command=open_shop)
#  window in shop


# def open_catalog(k = 0):
#     if k == 0:
#         obj.list.place_forget()
#     elif k == 1:
#         obj.list.place(x=50,y=20)
#     elif k == 2:
#         obj.list.place(x=50,y=20)
#     elif k == 3:
#         obj.list.place(x=50,y=20)
# obj.shop_list[0].configure(command = lambda:open_catalog(1))
# obj.shop_list[1].configure(command = lambda:open_catalog(2))
# obj.shop_list[2].configure(command = lambda:open_catalog(3))
# obj.list_btn_c.configure(command = lambda:open_catalog(0))
 
# obj.droper_btn.configure(command=cfg.cash)
cfg.root.mainloop()
