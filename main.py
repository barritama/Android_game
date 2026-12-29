import pygame

from constants import *
from logger import log_state

pygame.init()

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print("Screen width: 1280\nScreen height: 720")

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

while True:
    log_state()
    for event in pygame.event.get():
        pass
    screen.fill('black')
    display.flip()


if __name__ == "__main__":
    main()
