import pygame
from constants import SCREEN_HEIGHT,SCREEN_WIDTH
from logger import log_state
from player import Player

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt :float= 0.0
    screen= pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    player_object = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 )
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # checks if the window close button is pressed
                return # and exist the game loop (closes the window)
        screen.fill("black")
        player_object.update(dt)
        player_object.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) /1000
        
        


if __name__ == "__main__":
    main()
