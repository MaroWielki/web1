import asyncio
import sys
from math import floor
import pygame
from pygame import K_ESCAPE


pygame.init()
screen=pygame.display.set_mode((1066, 600))
clock = pygame.time.Clock()
pygame.font.init()
font = pygame.font.SysFont('comicsans', 30)

async def main():
    last_update_time=0
    real_fps=1

    while True:


        real_fps = pygame.time.get_ticks() - last_update_time

        pygame.display.set_caption(str(floor(1000 / real_fps)))
        last_update_time = pygame.time.get_ticks()

        screen.fill("green")
        text=font.render("Hello from Pygame ",True,"black")
        screen.blit(text,(50,50))


        pygame.display.update()

        clock.tick(500)
        await asyncio.sleep(0)  # You must include this statement in your main loop. Keep the argument at 0.




        for events in pygame.event.get():
            if events.type == pygame.QUIT:
                pygame.quit()
                exit()
            if events.type == pygame.KEYDOWN:
                if events.key == K_ESCAPE:
                    pygame.quit()
                    exit()


asyncio.run(main())