import pygame as py

import json
BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)

IMG_background = py.image.load("asets/Image/other/background.png")
IMG_conv1 = py.image.load("asets/Image/other/convert1.png")
IMG_conv1 = py.transform.scale(IMG_conv1, (1100, 125))
IMG_conv2 = py.image.load("asets/Image/other/convert2.png")
IMG_conv2 = py.transform.scale(IMG_conv2, (1100, 125))
IMG_conv3 = py.image.load("asets/Image/other/convert3.png")
IMG_conv3 = py.transform.scale(IMG_conv3, (1100, 125))
IMG_salezone = py.image.load("asets/Image/other/sale.png")
IMG_salezone = py.transform.scale(IMG_salezone, (100, 100))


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
