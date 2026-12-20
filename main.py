import pygame
from constants import SCREEN_HEIGHT,SCREEN_WIDTH
from logger import log_state
from player import Player

def main():
    pygame.init() # starts the pygame 
    clock = pygame.time.Clock()
    dt :float= 0.0
    screen= pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT)) # sets the screen
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    player_object = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 ) #init the player
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # checks if the window close button is pressed
                return # and exist the game loop (closes the window)
        screen.fill("black") # fills the scree with a black background
        player_object.update(dt) #calls the Player object update funktion (rotation/movement)
        player_object.draw(screen) #calss the draw method to draw the player
        pygame.display.flip() # reders everything on the screen
        dt = clock.tick(60) /1000 # fixes the frame rate to 60 and calculates dt needed for update(moving)
        
        


if __name__ == "__main__":
    main()
