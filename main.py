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
list_shop = ["дропери","бусти","бонуси"]
button_shop = ["Магазин","Бустери","Бонус"]
button_shop_cl = ["Магазин","Бустери","Бонус"]
for i in range(len(button_shop)):
    t = ut.Button(button_shop[i],(20,20+70*i),170,50,(128,255,149),8)
    c = ut.Button("X",(200,250),30,30,(128,255,149),8)
    k = ut.List(WIDTH-250-20,20,250,300,(150,150,150),8)
    button_shop[i] = t
    button_shop_cl[i] = c
    list_shop[i] = k

# #Logistics
Stign_Var = 4
for i in range(len(button_shop)):
    button_shop[i].onclick(lambda:open_shop_coef(i))
    button_shop_cl[i].onclick(lambda:open_shop_coef(3))
def render_button():
    for i in range(len(button_shop)):
        button_shop[i].update()
        button_shop[i].render(screen)
        button_shop_cl[i].update(offset=list_shop[i].cord)
        button_shop_cl[i].render(list_shop[i].image)
def open_shop_coef(k):
    global Stign_Var
    if k == 3:
        Stign_Var=3
    elif k == 2:
        Stign_Var=2
    elif k == 1:
        Stign_Var=1
    elif k == 0:
        Stign_Var=0
def open_shop():
    global Stign_Var
    if Stign_Var == 0:
        SHOP_droper()
    elif Stign_Var == 1:
        SHOP_up()
    elif Stign_Var == 2:
        SHOP_bonus()
    elif Stign_Var == 3:
        pass
# render list
def SHOP_droper():
    list_shop[0].render(screen)
def SHOP_up():
    list_shop[1].render(screen)
def SHOP_bonus():
    list_shop[2].render(screen)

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
total_money = ut.Text(count,(160,20),(210,50),(0,255,0),32)
total_money_sym = ut.Text("$:",(160,20),(120,50),(0,255,0),32)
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
tested_droper = ut.Dropper(JSON[1]["texture"],(500,500),screen)
tested_button = ut.Button("test",(20,500),100,30,(150,150,150),8)
def buy():
    JSON[1]["status"] = "True"
tested_button.onclick(buy)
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
    render_button()
    open_shop()

    total_time.update_text(time)
    total_time.render(screen)

    total_money.update_text(str(JSON[0]["money"]))
    total_money.render(screen)
    total_money_sym.render(screen)

    tested_button.render(screen)
    tested_button.update()
    tested_droper.status_render(JSON[1]["status"])
    



    py.display.flip()
    clock.tick(FPS) 
py.quit()