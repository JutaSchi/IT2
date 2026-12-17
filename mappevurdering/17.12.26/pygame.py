import pygame as pg

pg.init()
width=500
height=500
vindu=pg.display.set_mode([width], [height])


print(type(vindu))
fint = pg.font.SysFont("Times new roman", 26)

resume= True
while resume:

    for event in pg.event.get():
        if event.type==pg.QUIT:
            fortsett=False

vindu.fill((255,255,255))
pg.Color("#412020")



pg.draw.cricle(vindu, (255, 0 , 0) (100, 250, 50))



pg.quit()