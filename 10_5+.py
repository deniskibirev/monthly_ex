import pygame
import numpy as np

RES = WIDTH, HEIGHT = 800, 800
FPS = 0
TILE = 10
W, H = WIDTH// TILE, HEIGHT// TILE 

pygame.init()
surface = pygame.display.set_mode(RES)
surface.fill(pygame.Color("black"))
clock = pygame.time.Clock()

current_field = np.zeros((H, W), dtype=float)
next_field = np.zeros((H, W), dtype=float)

#сетка
[pygame.draw.line(surface, pygame.Color('dimgray'), (x, 0), (x, HEIGHT)) for x in range(0, WIDTH, TILE)]
[pygame.draw.line(surface, pygame.Color('dimgray'), (0, y), (WIDTH, y)) for y in range(0, HEIGHT, TILE)]

#по часовой нумерация, начиная с самого левого сверху
oct_coordinates = [
    (0.4*WIDTH, 0.3*HEIGHT),#1
    (0.6*WIDTH, 0.3*HEIGHT),#2
    (0.7*WIDTH, 0.4*HEIGHT),#3
    (0.7*WIDTH, 0.6*HEIGHT),#4
    (0.6*WIDTH, 0.7*HEIGHT),#5
    (0.4*WIDTH, 0.7*HEIGHT),#6
    (0.3*WIDTH, 0.6*HEIGHT),#7
    (0.3*WIDTH, 0.4*HEIGHT)#8
]

#угловые треугольники
angle1 = [
    (TILE, TILE),
    (TILE, 0.3*HEIGHT),
    (0.3*WIDTH, TILE)
]

angle2 = [
    (WIDTH - TILE, TILE),
    (0.7*WIDTH, TILE),
    (WIDTH - TILE, 0.3*HEIGHT)
]

angle3 = [
    (WIDTH - TILE, HEIGHT - TILE),
    (WIDTH-TILE, 0.7*HEIGHT),
    (0.7*WIDTH, HEIGHT-TILE)
]

angle4 = [
    (TILE, HEIGHT - TILE),
    (TILE, 0.7*HEIGHT),
    (0.3*WIDTH, HEIGHT-TILE)
]

#восьмиугольник внутренний
pygame.draw.polygon(surface, (0, 0, 0), oct_coordinates)

#восьмиугольник внешний
pygame.draw.polygon(surface, (1, 0, 0), angle1)
pygame.draw.polygon(surface, (1, 0, 0), angle2)
pygame.draw.polygon(surface, (1, 0, 0), angle3)
pygame.draw.polygon(surface, (1, 0, 0), angle4)
pygame.draw.rect(surface, (1, 0, 0), (0, 0, WIDTH, TILE+1))
pygame.draw.rect(surface, (1, 0, 0), (WIDTH - TILE, 0, WIDTH - TILE, HEIGHT))
pygame.draw.rect(surface, (1, 0, 0), (0, HEIGHT-TILE, WIDTH, HEIGHT-TILE))
pygame.draw.rect(surface, (1, 0, 0), (0, 0, TILE+1, HEIGHT))

#заполняю единицами внутренние значения
for x in range(1, W):
    for y in range(1, H):
        if surface.get_at((x*TILE, y*TILE)) == (1, 0, 0):
            current_field[x][y] = 0
            next_field[x][y] = 0
        if surface.get_at((x*TILE, y*TILE)) == (0, 0, 0):
            current_field[x][y] = 1
            next_field[x][y] = 1


while True:
    [exit() for i in pygame.event.get() if i.type == pygame.QUIT]

    col = pygame.Color(0, 0, 0)
    for x in range(1, W):
        for y in range(1, H):
            if surface.get_at((x*TILE, y*TILE)) != (0, 0, 0) and surface.get_at((x*TILE, y*TILE)) != (1, 0, 0):
                if current_field[x][y] >= 0.0001:
                    col.hsva = ((current_field[x][y]*375)%380, 100, 100, 100)
                    pygame.draw.circle(surface, col, (x*TILE, y*TILE), np.ceil(TILE/2))
                next_field[x][y] = (current_field[y-1][x] + current_field[y+1][x] + current_field[y][x-1] + current_field[y][x+1])/4
    current_field = next_field
    
    pygame.display.flip()
    clock.tick(FPS)