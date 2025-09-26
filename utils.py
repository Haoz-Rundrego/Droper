import pygame as py
import json
BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
py.init()
py.mixer.init()
IMG_background = py.image.load("asets/Image/other/background.png")
IMG_conv1 = py.image.load("asets/Image/other/convert1.png")
IMG_conv1 = py.transform.scale(IMG_conv1, (1100, 125))
IMG_conv2 = py.image.load("asets/Image/other/convert2.png")
IMG_conv2 = py.transform.scale(IMG_conv2, (1100, 125))
IMG_conv3 = py.image.load("asets/Image/other/convert3.png")
IMG_conv3 = py.transform.scale(IMG_conv3, (1100, 125))
IMG_salezone = py.image.load("asets/Image/other/sale.png")
IMG_salezone = py.transform.scale(IMG_salezone, (100, 100))

Sound_shop = py.mixer.Sound("asets/Sound/buy.mp3")
Sound_sell = py.mixer.Sound("asets/Sound/sale.mp3")
Sound_ambiend1 = py.mixer.Sound("asets/Sound/Aria Math.mp3")
# Sound_ambiend = py.mixer.Sound("sell.wav")

def play(sound,vol=0.5):
    sound.set_volume(vol)
    sound.play()

def load(filename = "stats.json"):
    with open (filename,"r",encoding="utf-8") as loader:
        return json.load(loader)
def save(name,filename):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(name, f, indent=2, ensure_ascii=False)

def position():
    pos = py.mouse.get_pos()
    print(pos)
    return(pos)

load("data.json")
# __________________________________________________________________
class Block():
        def __init__(self,block_texture,pos,size=(45,45)):
            self.pos = pos
            self.block_texture = py.image.load(block_texture)
            self.block_texture = py.transform.scale(self.block_texture,size)

            self.block = self.block_texture.get_rect()
            self.block.center = pos

        def render(self,screen):
            screen.blit(self.block_texture, self.block)

        def go(self,end_pos,speed,screen):          
            go_x = end_pos[0]
            go_y = end_pos[1]

            dx = go_x - self.block.centerx
            dy = go_y - self.block.centery
            distance = (dx**2 + dy**2) ** 0.5 
            if distance > speed:  # рухаємося, поки не дійшли
                self.block.centerx += dx / distance * speed
                self.block.centery += dy / distance * speed
            screen.blit(self.block_texture, self.block)
# __________________________________________________________________
class Dropper():
    def __init__(self,texture,cord,screen,size=(200,300)):
        self.cord = cord
        self.screen = screen
        self.texture = py.image.load(texture)
        self.texture = py.transform.scale(self.texture, size)
    
    def status_render(self,status):
        self.status = status
        if status == "False":
            pass
        elif status == "True":
            self.screen.blit(self.texture,self.cord)


# __________________________________________________________________
class Text():
    def __init__(self, text, cord, size=(100,50), color=(255,0,0), font_size=32, bg_color=None):
        self.cord = cord
        self.rect = py.Rect(cord, size)
        self.font = py.font.SysFont("arial", font_size)
        self.text = text
        self.color = color
        self.bg_color = bg_color  # колір фону під текстом
        self.update_text(self.text)

    def update_text(self, new_text):
        self.text = new_text
        self.text_image = self.font.render(self.text, True, self.color)
        self.text_rect = self.text_image.get_rect(center=self.rect.center)

    def render(self, surface):
        if self.bg_color is not None:
            py.draw.rect(surface, self.bg_color, self.rect)
        surface.blit(self.text_image, self.text_rect)
# __________________________________________________________________
class List(): 
    def __init__(self, x, y, lon, hei, color, rad=0): 
        # координати на екрані
        self.cord = (x, y) 
        # створюємо поверхню
        self.image = py.Surface((lon, hei), py.SRCALPHA)
        # малюємо прямокутник на цій поверхні
        py.draw.rect(self.image, color, (0, 0, lon, hei), border_radius=rad) 
        self.rect = self.image.get_rect(topleft=self.cord) 

    def render(self, screen): 
        screen.blit(self.image, self.cord)
# _________________________________________________________________
class Button():
    def __init__(self, text, cord, wid, hei, color, rad=0, text_color=(0,0,0),font_size=36):
        self.rect = py.Rect(cord, (wid, hei))
        self.rect_image = py.Surface((wid, hei), py.SRCALPHA)
        self.rect_image_active = py.Surface((wid, hei), py.SRCALPHA)

        py.draw.rect(self.rect_image, color, (0, 0, wid, hei), border_radius=rad)
        lighter = tuple(min(c+50, 255) for c in color)
        py.draw.rect(self.rect_image_active, lighter, (0, 0, wid, hei), border_radius=rad)
        
        self.text=text
        self.text_color = text_color
        self.font = py.font.Font(None, font_size)
        self.text_image = self.font.render(text, True, text_color)
        self.text_rect = self.text_image.get_rect(center=self.rect.center)

        self.active = False
        self.fn = None
        self._was_pressed = False  # новий прапорець
    def update(self, offset=(0,0)):
        x, y = py.mouse.get_pos()
        x -= offset[0]
        y -= offset[1]

        collision = self.rect.collidepoint(x, y)
        self.active = collision

        if collision:
            pressed = py.mouse.get_pressed()[0]
            # виклик тільки при **першому кадрі натискання**
            if pressed and not self._was_pressed:
                if self.fn:
                    self.fn()
            self._was_pressed = pressed
        else:
            self._was_pressed = False

    def set_text(self, new_text):
        self.text_image = self.font.render(new_text, True, self.text_color)
        self.text_rect = self.text_image.get_rect(center=self.rect.center)

    def render(self, surface):
        if self.active:
            surface.blit(self.rect_image_active, (self.rect.x, self.rect.y))
        else:
            surface.blit(self.rect_image, (self.rect.x, self.rect.y))
        surface.blit(self.text_image, self.text_rect)

    def onclick(self, fn):
        self.fn = fn
    
# __________________________________________________________________
JSON = load("data.json")
def backup():
    JSON[0]["money"] = 15000
    JSON[0]["SECOND"] = 0
    JSON[0]["MINUTE"] = 45
    JSON[0]["HOUR"] = 0
    JSON[0]["colect1"] = 0
    JSON[0]["colect2"] = 0
    JSON[0]["colect3"] = 0 
    JSON[0]["colect4"] = 0
    JSON[0]["colect1_title"] = "1 minute: +500"
    JSON[0]["colect2_title"] = "5 minute: +2500"
    JSON[0]["colect3_title"] = "10 minute: +10000"
    JSON[0]["colect4_title"] = "30 minute: +50000"

    JSON[1]["droper_first"]= 1
    JSON[1]["texture"]= "asets/Image/dropers/Droper.png"
    JSON[1]["block"] = "asets/Image/ore/EmeraldCrystal.png"
    JSON[1]["lvl"]= 1
    JSON[1]["status"]= "False"
    JSON[1]["price"]= 1000
    JSON[1]["pay"]= 10
    JSON[1]["upgrade"]= 1500
    JSON[1]["buy_title"]= "dropper #1: 1000"

    JSON[2]["droper_second"]= 1
    JSON[2]["texture"]= "asets/Image/dropers/Droper4.png"
    JSON[2]["block"] = "asets/Image/ore/RubyCrystal.png"
    JSON[2]["lvl"]= 1
    JSON[2]["status"]= "False"
    JSON[2]["price"]= 2500
    JSON[2]["pay"]= 25
    JSON[2]["upgrade"]= 5000
    JSON[2]["buy_title"]= "dropper #2: 2500"

    JSON[3]["droper_thirdth"]= 1
    JSON[3]["texture"]= "asets/Image/dropers/Droper2.png"
    JSON[3]["block"] = "asets/Image/ore/AmetistCrystal.png"
    JSON[3]["lvl"]= 1
    JSON[3]["status"]= "False"
    JSON[3]["price"]= 10000
    JSON[3]["pay"]= 100
    JSON[3]["upgrade"]= 3000
    JSON[3]["buy_title"]= "dropper #3: 10000"

    JSON[4]["droper_fourth"]= 1
    JSON[4]["texture"]= "asets/Image/dropers/Droper3.png"
    JSON[4]["block"] = "asets/Image/ore/EnergyCrystal.png"
    JSON[4]["lvl"]= 1
    JSON[4]["status"]= "False"
    JSON[4]["price"]= 50000
    JSON[4]["pay"]= 1000
    JSON[4]["upgrade"]= 75000
    JSON[4]["buy_title"]= "dropper #4: 50000"
    
    save(JSON,"data.json")