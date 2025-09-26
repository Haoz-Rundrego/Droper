import json
import utils as ut
import pygame as py

# __________________________________________________________________
# Vic = ut.load("data.json")
# Vic[0]["HP"]+=50
# ut.save(Vic,"data.json")
# print(Vic[0]["HP"])
# __________________________________________________________________
# pygame setup
py.font.init()
py.mixer.init()
py.init()
BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
JSON = ut.load("data.json")
FPS = 30
WIDTH = 1280
HEIGHT = 720
screen = py.display.set_mode((WIDTH, HEIGHT))
background = py.transform.scale(ut.IMG_background, (WIDTH, HEIGHT))
clock = py.time.Clock()
running = True


# __________________________________________________________________
# ### SHOP 
# ## Objects
# #Buttton
list_shop = ["дропери","бусти","бонуси","setings"]
button_shop = ["Магазин","Бустери","Бонус","setings"]
button_shop_cl = ["Магазин","Бустери","Бонус","setings"]
for i in range(len(button_shop)):
    t = ut.Button(button_shop[i],(20,20+70*i),170,50,(128,255,149),8)
    c = ut.Button("X",(200,300),30,30,(250,10,10),8,(255,255,255))
    k = ut.List(WIDTH-250-20,20,250,350,(150,150,150),8)
    button_shop[i] = t
    button_shop_cl[i] = c
    list_shop[i] = k
# ##// all type script
droper_button_shop = [JSON[1]["buy_title"],JSON[2]["buy_title"],JSON[3]["buy_title"],JSON[4]["buy_title"]]
up_button_shop = ["dropper #1 up:" +str(JSON[1]["upgrade"]),"dropper #2 up:" +str(JSON[2]["upgrade"]),"dropper #3 up:" +str(JSON[3]["upgrade"]),"dropper #4 up:" +str(JSON[4]["upgrade"]),]
bonus_button_shop = [JSON[0]["colect1_title"],JSON[0]["colect2_title"],JSON[0]["colect3_title"],JSON[0]["colect4_title"]]
seting_button_shop = ["<",JSON[0]["music"],">","+","-"]

def bonus_buy(index):
    if index == 0 and JSON[0]["MINUTE"]>=1 and JSON[0]["colect1"] == 0:
        JSON[0]["money"]+=500
        JSON[0]["colect1"] = 1
        JSON[0]["colect1_title"] = "Colect"
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        bonus_button_shop[0].set_text(JSON[0]["colect1_title"])
    if index == 1 and JSON[0]["MINUTE"]>=5 and JSON[0]["colect2"] == 0:
        JSON[0]["money"]+=2500
        JSON[0]["colect2"] = 1
        JSON[0]["colect2_title"] = "Colect"
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        bonus_button_shop[1].set_text(JSON[0]["colect2_title"])
    if index == 2 and JSON[0]["MINUTE"]>=10 and JSON[0]["colect3"] == 0:
        JSON[0]["money"]+=10000
        JSON[0]["colect3"] = 1
        JSON[0]["colect3_title"] = "Colect"
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        bonus_button_shop[2].set_text(JSON[0]["colect3_title"])
    if index == 3 and JSON[0]["MINUTE"]>=30 and JSON[0]["colect4"] == 0:
        JSON[0]["money"]+=50000
        JSON[0]["colect4"] = 1
        JSON[0]["colect4_title"] = "Colect"
        ut.save(JSON,"data.json")  
        ut.play(ut.Sound_shop)
        bonus_button_shop[3].set_text(JSON[0]["colect4_title"])
        
def up_buy(index):
    if index == 0 and JSON[0]["money"]>=JSON[1]["upgrade"]:
        JSON[0]["money"]-=JSON[1]["upgrade"]
        JSON[1]["pay"]*=1.5
        JSON[1]["upgrade"]*=2
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        up_button_shop[0].set_text("dropper #1 up:" +str(JSON[1]["upgrade"]))
    if index == 1 and JSON[0]["money"]>=JSON[2]["upgrade"]:
        JSON[0]["money"]-=JSON[2]["upgrade"]
        JSON[2]["pay"]*=1.5
        JSON[2]["upgrade"]*=2
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        up_button_shop[1].set_text("dropper #2 up:" +str(JSON[2]["upgrade"]))
    if index == 2 and JSON[0]["money"]>=JSON[3]["upgrade"]:
        JSON[0]["money"]-=JSON[3]["upgrade"]
        JSON[3]["pay"]*=1.5
        JSON[3]["upgrade"]*=2
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        up_button_shop[2].set_text("dropper 3 up:" +str(JSON[3]["upgrade"]))
    if index == 3 and JSON[0]["money"]>=JSON[4]["upgrade"]:
        JSON[0]["money"]-=JSON[4]["upgrade"]
        JSON[4]["pay"]*=1.5
        JSON[4]["upgrade"]*=2
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        up_button_shop[3].set_text("dropper #4 up:" +str(JSON[4]["upgrade"]))

def droper_buy(index):
    if index == 0 and JSON[0]["money"]>=JSON[1]["price"] and JSON[1]["status"] == "False":
        JSON[0]["money"] -=JSON[1]["price"]
        JSON[1]["status"] = "True"
        JSON[1]["buy_title"] = "has buy"
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        droper_button_shop[0].set_text(JSON[1]["buy_title"])
    if index == 1 and JSON[0]["money"]>=JSON[2]["price"] and JSON[2]["status"] == "False":
        JSON[0]["money"] -=JSON[2]["price"]
        JSON[2]["status"] = "True"
        JSON[2]["buy_title"] = "has buy"
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        droper_button_shop[1].set_text(JSON[2]["buy_title"])
    if index == 2 and JSON[0]["money"]>=JSON[3]["price"] and JSON[3]["status"] == "False":
        JSON[0]["money"] -=JSON[3]["price"]
        JSON[3]["status"] = "True"
        JSON[3]["buy_title"] = "has buy"
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        droper_button_shop[2].set_text(JSON[3]["buy_title"])
    if index == 3 and JSON[0]["money"]>=JSON[4]["price"] and JSON[4]["status"] == "False":
        JSON[0]["money"] -=JSON[4]["price"]
        JSON[4]["status"] = "True"
        JSON[4]["buy_title"] = "has buy"
        ut.save(JSON,"data.json")
        ut.play(ut.Sound_shop)
        droper_button_shop[3].set_text(JSON[4]["buy_title"])


def seting_buy(index):
    if index == 0:
        pass
    if index == 1:
        pass
    if index == 2:
        pass
    if index == 3:
        pass
    if index == 4:
        pass
    


for i in range(len(seting_button_shop)):
    
    if i == 0 or i == 2:
        setg = ut.Button(seting_button_shop[i],(20+55*i,20),100,50,(226,226,113),8,)
        seting_button_shop[i] = setg
        seting_button_shop[i].onclick(lambda i=i: seting_buy(i))
    elif i == 1:
        setg = ut.Button(seting_button_shop[i],(20,90),210,50,(226,226,113),8,)
        seting_button_shop[i] = setg
        seting_button_shop[i].onclick(lambda i=i: seting_buy(i))
    elif i == 3:
        setg = ut.Button(seting_button_shop[i],(20,160),100,50,(226,226,113),8,)
        seting_button_shop[i] = setg
        seting_button_shop[i].onclick(lambda i=i: seting_buy(i))
    elif i == 4:
        setg = ut.Button(seting_button_shop[i],(130,160),100,50,(226,226,113),8,)
        seting_button_shop[i] = setg
        seting_button_shop[i].onclick(lambda i=i: seting_buy(i))


for i in range(len(droper_button_shop)):
    duck = ut.Button(droper_button_shop[i],(20,20+70*i),210,45,(226,226,113),8)
    up = ut.Button(up_button_shop[i],(20,20+70*i),210,45,(226,226,113),8,(0,0,0),28)
    bount = ut.Button(bonus_button_shop[i],(20,20+70*i),210,45,(226,226,113),8)
    

    droper_button_shop[i] = duck
    up_button_shop[i] = up
    bonus_button_shop[i] = bount   


    droper_button_shop[i].onclick(lambda i=i: droper_buy(i))
    up_button_shop[i].onclick(lambda i=i: up_buy(i))
    bonus_button_shop[i].onclick(lambda i=i: bonus_buy(i))


# #Logistics
Stign_Var = 4
for i in range(len(button_shop)):
    button_shop[i].onclick(lambda i=i:open_shop_coef(i))
    button_shop_cl[i].onclick(lambda:open_shop_coef(4))
def render_button():
    for i in range(len(button_shop)):
        button_shop[i].update()
        button_shop[i].render(screen)
        button_shop_cl[i].update(offset=list_shop[i].cord)
        button_shop_cl[i].render(list_shop[i].image)
def open_shop_coef(k):
    global Stign_Var
    Stign_Var = k
def open_shop():
    global Stign_Var
    if Stign_Var == 0:
        SHOP_droper()
    elif Stign_Var == 1:
        SHOP_up()
    elif Stign_Var == 2:
        SHOP_bonus()
    elif Stign_Var == 3:
        SHOP_seting()
# render list
def SHOP_droper():
    global Stign_Var
    if Stign_Var == 0:
        list_shop[0].render(screen)
        for i in range(len(droper_button_shop)):
            droper_button_shop[i].update(offset=list_shop[0].cord)
            droper_button_shop[i].render(list_shop[0].image)

def SHOP_up():
    global Stign_Var
    if Stign_Var == 1:
        list_shop[1].render(screen)
        for i in range(len(up_button_shop)):
            up_button_shop[i].update(offset=list_shop[1].cord)
            up_button_shop[i].render(list_shop[1].image)
    
def SHOP_bonus():
    global Stign_Var
    if Stign_Var == 2:
        list_shop[2].render(screen)
        for i in range(len(bonus_button_shop)):
            bonus_button_shop[i].update(offset=list_shop[2].cord)
            bonus_button_shop[i].render(list_shop[2].image)

def SHOP_seting():
    global Stign_Var
    if Stign_Var == 3:
        list_shop[3].render(screen) 
        for i in range(len(seting_button_shop)):
            seting_button_shop[i].update(offset=list_shop[3].cord)
            seting_button_shop[i].render(list_shop[3].image) 
# ## Timer
TIMER = [JSON[0]["HOUR"],JSON[0]["MINUTE"],JSON[0]["SECOND"]] #hour,minute,second
time = ""
FRAME = 0 
def clocks():
    global FRAME,TIMER,time
    time = f"{TIMER[0]}:{TIMER[1]}:{TIMER[2]}"
    FRAME+=1
    if FRAME == FPS:
        FRAME = 0
        JSON[0]["SECOND"]+=1
        ut.save(JSON,"data.json")
        TIMER[2] = JSON[0]["SECOND"]
        print(time)
    if JSON[0]["SECOND"] == 59:
        JSON[0]["MINUTE"]+=1
        ut.save(JSON,"data.json")
        JSON[0]["SECOND"]=0
        TIMER[1] = JSON[0]["MINUTE"]
    if JSON[0]["MINUTE"] == 59:
        JSON[0]["HOUR"]+=1
        JSON[0]["MINUTE"]=0
        ut.save(JSON,"data.json")
        TIMER[0] = JSON[0]["HOUR"]  
total_time = ut.Text(time,(450,20),(210,50),(255,0,0),40)
# # Money
count = str({JSON[0]["money"]})
total_money_sym = ut.Text("$:",(150,20),(120,50),(0,255,0),32)
total_money = ut.Text(count,(total_money_sym.cord[0]+20,20),(210,50),(0,255,0),32)

# __________________________________________________________________
# ### CONVENTORY, DROPPER AND SALE ZONE
# # # Convert
conv_count = 0
def conv_ren():
    global conv_count
    conv_count +=1
    if conv_count in range(60,90): 
        screen.blit(ut.IMG_conv3,(30,590))
        conv_count =0
    elif  conv_count in range(30,60):
        screen.blit(ut.IMG_conv2,(30,590))
    elif conv_count in range(0,30):
        screen.blit(ut.IMG_conv1,(30,590))
    
# # # # # # # # TESTET CODE ZONE # # # # # # # #
droper_list = ["emerald","ruby","ametist","energy_crystal"]
block_list = ["emerald","ruby","ametist","energy_crysta"]
for i in range(len(droper_list)):
    d = ut.Dropper(JSON[i+1]["texture"],(50+i*270,340),screen,(250,300))
    droper_list[i] = d
    b = ut.Block(JSON[i+1]["block"],(175+i*270,490),(200,200)) 
    block_list[i] = b

# висота 600 на конвеєрі, спавн на 490

speed_conv = [5,4,3,2]
def ruby():
    for i in range(len(block_list)):
            if block_list[i].block.centerx >=1200 and block_list[i].block.centery >=600 and JSON[1+i]["status"] == "True":
                block_list[i].block.center = block_list[i].pos
            if block_list[i].block.centery < 600 and JSON[i+1]["status"] == "True":
                block_list[i].render(screen)
                block_list[i].block.centery +=speed_conv[i]
            if block_list[i].block.centery >= 600 and block_list[i].block.centerx <1200:
                block_list[i].block.centerx +=speed_conv[i]
                block_list[i].render(screen)
                if block_list[i].block.centerx >= 1200:
                    JSON[0]["money"] += JSON[1+i]["pay"]
                    ut.save(JSON,"data.json")

def render_droper():
    for i in range(len(droper_list)):    
        droper_list[i].status_render(JSON[i+1]["status"])
        
# __________________________________________________________________
while running:
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
    clocks()

    screen.blit(background,(0,0)) 

# conventory
    conv_ren()
# shop
    screen.blit(ut.IMG_salezone,(1150,580))
    render_button()
    open_shop() 
    
    render_droper()
    # emerald()
    ruby()
    total_time.update_text(time)
    total_time.render(screen)

    total_money.update_text(str(JSON[0]["money"]))
    total_money.render(screen)
    total_money_sym.render(screen)





    py.display.flip()
    clock.tick(FPS) 
py.quit()