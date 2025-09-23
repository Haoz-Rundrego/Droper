import utils as ut
import config as cfg

import tkinter as tk
import customtkinter as ctk
import time
import json
import random as rn

# кнопка відкриття магазину
shop_btn_cord =[[10,10],[100,400]]
shop_btn_o = ut.Button(cfg.root,text="натисни аби відкрити магазин",width=80,height=20) #open shop
shop_btn_o.place(x=shop_btn_cord[0][0],y=shop_btn_cord[0][1])

# магазин
shop = ut.Frame(cfg.root,width=400,height=450, fg_color="#616161",corner_radius=15) #SHOP PLATFORM

shop_lable = ut.Label(shop,text="Магазин 'чарівні гноми'",width=250,height=40,fg_color="#616161",font=("Arial",24,"bold")) #H1 NAME SHOP
shop_lable.place(x=75,y=10)

shop_btn_c = ut.Button(shop,text="Закрити магазин",width=200,height=40) #close shop
shop_btn_c.place(x=shop_btn_cord[0][0],y=shop_btn_cord[0][1])


shop_list = ["Бурові установки","Інструменти⛏️🔩","Бустери🧪✨"] # ALL catalog
for lable in range(len(shop_list)):
    shop_list[lable] = ut.Button(shop,text=shop_list[lable],width=240,height=40,font=("Arial",24,"bold"),fg_color="#65DE65")
    shop_list[lable].place(x=80,y=50 +70*lable)
# shop - catalog

#list = ut.ScrollFrame(shop,width=300,height=410)
# list.place(x=50,y=20)
# list_btn_c = ut.Button(list,text="✕ Закрити",width=100,height=30,fg_color="#D13131")
# list_btn_c.place(x=50, y=20)

# дропери
# droper_value = 1
# droper_btn =ut.Button(cfg.root,text=f"Drop {droper_value}",width=50,height=20,corner_radius=5)
# droper_btn.place(x=10,y=600)