import utils as ut
import config as cfg

import tkinter as tk
import customtkinter as ctk
import time
import json
import random as rn

# кнопка відкриття магазину
btn = ut.Button(cfg.root,text="натисни аби відкрити магазин",width=80,height=20)
btn.place(x=10,y=10)
# магазин
shop = ut.Frame(cfg.root,width=400,height=450, fg_color="#616161",corner_radius=15)
shop_list = ["Дропери","Інструменти","Предмети"]
for lable in range(len(shop_list)):
    shop_list[lable] = ut.Button(shop,text=shop_list[lable],width=150,height=30)
    shop_list[lable].place(x=10,y=50 +50*lable)


# дропери
droper_value = 1
droper_btn =ut.Button(cfg.root,text=f"Drop {droper_value}",width=50,height=20,corner_radius=5)
droper_btn.place(x=10,y=600)