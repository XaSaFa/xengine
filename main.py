import pygame
from xengine0 import *

# CONSTANTS
screen_WIDTH = 800
screen_HEIGHT = 600
BACKGROUND_COLOR = (0, 0, 0,)
NAME = "Prueba"
FPS = 30

# Initiate pygame
pygame.init()
screen = pygame.display.set_mode((screen_WIDTH, screen_HEIGHT))
pygame.display.set_caption(NAME)
clock = pygame.time.Clock()

# Characters:

ufo = Character(screen, 1, 0, 0, 5)
ufo.add_animation("assets/enemies/ufo_idle.png", 0, 9, 100, 64, 64, 0)


# Game loop
running = True
while running:
    current_time = pygame.time.get_ticks()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((50, 50, 50))

    ufo.draw()

    pygame.display.update()
    clock.tick(FPS)
