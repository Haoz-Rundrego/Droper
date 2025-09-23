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
# Open and Close shop
buton_op = ut.Button("Магазин🏪",(20,20),150,50,(128,255,149),8)
buton_cl = ut.Button("X",(235,335),45,45,(250,5,5),10,(255,255,255))
shop = ut.List(950,20,300,400,(150,150,150),25)

shop_status = 0
def open(): 
    global shop_status
    shop_status = 1
def close():
    global shop_status
    shop_status = 0
buton_op.onclick(open)
buton_cl.onclick(close)

# # #Shop atribute
# # Buttons
Shop_btn_name = ["Дропери","Бусти","Бонуси","X"]
Shop_btn=[]
Stign_var = 0
for i in range(len(Shop_btn_name)): 
    t = ut.Button(Shop_btn_name[i],(40,50+75*i),300-80,50,(128,255,149),6)
    Shop_btn.append(t)
    print(Shop_btn[i])
def shop_type0():
    global Stign_var
    Stign_var =0
def shop_type1():
    global Stign_var
    Stign_var =1
def shop_type2():
    global Stign_var
    Stign_var =2
def shop_type3():
    global Stign_var
    Stign_var =3
    
        
Shop_btn[0].onclick(shop_type1)
Shop_btn[1].onclick(shop_type2)
Shop_btn[2].onclick(shop_type3)
Shop_btn[3].onclick(shop_type0)
Droper_shop = ut.List(0,0,300,400,(150,150,150),25)
Up_shop = ut.List(0,0,300,400,(150,150,150),25)
Bonus_shop = ut.List(0,0,300,400,(150,150,150),25)

# # Timer
TIMER = [0,0,0] #hour,minute,second
time = ""
FRAME = 0 
def clocks():
    global FRAME,TIMER,time
    FRAME+=1
    if FRAME == FPS:
        FRAME = 0
        JSON[1]["SECOND"]+=1
        ut.save(JSON,"data.json")
        TIMER[2] = JSON[1]["SECOND"]
        print(time)
    if JSON[1]["SECOND"] == 59:
        JSON[1]["MINUTE"]+=1
        JSON[1]["SECOND"]=0
        ut.save(JSON,"data.json")
        TIMER[1] = JSON[1]["MINUTE"]
    if JSON[1]["MINUTE"] == 59:
        JSON[1]["HOUR"]+=1
        JSON[1]["MINUTE"]=0
        ut.save(JSON,"data.json")
        TIMER[0] = JSON[1]["HOUR"]
    time = f"{TIMER[0]}:{TIMER[1]}:{TIMER[2]}"
total_time = ut.Text(time,(450,20),(210,50),(255,0,0),40)
# # Money
count = str({JSON[0]["money"]})
total_money = ut.Text(count,(160,20),(210,50),(0,255,0),32)
total_money_sym = ut.Text("$:",(160,20),(120,50),(0,255,0),32)
# __________________________________________________________________
# ### CONVENTORY AND SALE ZONE
# # # Convert
conv_count = 0
def conv_ren():
    global conv_count
    conv_count +=1
    screen.blit(ut.IMG_droper_test,(50,370))
    if conv_count in range(60,90): 
        screen.blit(ut.IMG_conv3,(30,590))
        conv_count =0
    elif  conv_count in range(30,60):
        screen.blit(ut.IMG_conv2,(30,590))
    elif conv_count in range(0,30):
        screen.blit(ut.IMG_conv1,(30,590))
    screen.blit(ut.IMG_salezone,(1140,590))
    

# __________________________________________________________________
while running:
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
    clocks()

    screen.blit(background,(0,0)) 

# conventory
    conv_ren()

# Open and Close shop in cycle
    if Stign_var == 0 and shop_status ==1:
        shop.render(screen)
    elif Stign_var == 1:
        Droper_shop.render(shop.image)
        Shop_btn[3].update(offset=shop.cord)
        Shop_btn[3].render(Droper_shop.image)
    elif Stign_var == 2:
        Up_shop.render(shop.image)
        Shop_btn[3].update(offset=shop.cord)
        Shop_btn[3].render(Up_shop.image)
    elif Stign_var == 3:
        Bonus_shop.render(shop.image)
        Shop_btn[3].update(offset=shop.cord)
        Shop_btn[3].render(Bonus_shop.image)


    if shop_status == 1:
        shop.render(screen)
    else:
        pass
    
    for i in range(len(Shop_btn_name)-1):
        Shop_btn[i].update(offset=shop.cord)
        Shop_btn[i].render(shop.image)

    total_time.update_text(time)
    total_time.render(screen)

    total_money.update_text(str(JSON[0]["money"]))
    total_money.render(screen)
    total_money_sym.render(screen)

    buton_cl.update(offset=shop.cord)
    buton_cl.render(shop.image)
    buton_op.update()
    buton_op.render(screen)
    
    



    py.display.flip()
    clock.tick(FPS) 
py.quit()