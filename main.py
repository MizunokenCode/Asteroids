import sys
import pygame
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid 
from asteroidfield import AsteroidField
from shot import Shot
from score import HitScore, KillScore, ReviveScore


def main():
    pygame.init() # starts the pygame 

    # container set up
    updatable = pygame.sprite.Group() # creates a sprite group
    drawable = pygame.sprite.Group() # creates a sprite group
    asteroids = pygame.sprite.Group() #creats a sprite group
    shots = pygame.sprite.Group() #creats a sprite group
    ui_group =[]
    
    
    clock = pygame.time.Clock() #init the clock
    dt :float= 0.0
    
    Player.containers = (updatable, drawable) # future player objects will be in these 2 groups
    Shot.containers = (shots, drawable, updatable)
    player_object= Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 ) #init the player

    hit_score = HitScore() #creating HitScore object
    kill_score = KillScore()#creating KillScore object
    revive_score = ReviveScore()#creates Revive count
    ui_group.extend((hit_score,kill_score,revive_score))
    Asteroid.containers = (asteroids, updatable, drawable) #makes Astroid object part of theses groups
    AsteroidField.containers = (updatable)
    AsteroidField()
    
    screen= pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT)) # sets the screen
    
    
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    while True:
        #log_state() #logs the game with logger.py
        for event in pygame.event.get():
            if event.type == pygame.QUIT: # checks if the window close button is pressed
                return # and exist the game loop (closes the window)

        #for ui in ui_group: #renders the hit_score
         #   ui.render()
        
        screen.fill("black") # fills the scree with a black background
        
        updatable.update(dt) #calls the updateble group's update funktion (rotation/movement)
        
        for astroid in asteroids: # collision dectection between astriod and player
            if astroid.collides_with(player_object): 
                a = player_object.revive()
                if a == 1:
                    revive_score.subract()
                    for shot in shots:
                        shot.kill()
                    for astriod in asteroids:
                        astriod.kill()
                    
                else:
                    #log_event("player_hit")
                    print("Game over!")  
                    print(f"from {hit_score.hit} targets hit, {kill_score.kill} where kills")
                    sys.exit()

        for astriod in asteroids: # checks if astriods collide with shots if True kills astriod and shot
            for shot in shots:
                if astriod.collides_with(shot):
                    hit_score.add() #add's plus 1 to the hit_score
                    #log_event("asteroid_shot")
                    
                    kill_score.kill += astriod.split() # add's 0 or 1 to kill score and splits/kills the astriods
                    shot.kill()

        for sprite in drawable: # draws every sprite thats in drawable on its own
            sprite.draw(screen)

        for ui in ui_group:
            ui.render()
            ui.print(screen)
        #hit_score.print(screen) #draws the hit_score
        
        #screen.blit(scoreboard, SCORE_LOCATION) #prints the Rendered text at the logation
        pygame.display.flip() # reders everything on the screen
        
        dt = clock.tick(60) /1000 # fixes the frame rate to 60 and calculates dt needed for update(moving)
        
        


if __name__ == "__main__":
    main()
