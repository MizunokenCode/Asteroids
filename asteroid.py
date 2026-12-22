import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random
import math




class Asteroid(CircleShape):
    def __init__(self, x:float, y: float, radius: float,) -> None:
        super().__init__(x, y, radius,)
        color_index = random.randint(0,len(POSSIBLE_COLORS)-1)
        self.color = POSSIBLE_COLORS[color_index]
        self.speed_mod = POSSIBLE_SPEED_MODIFIER[color_index]

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, self.color, self.position, self.radius, LINE_WIDTH)

    def update(self, dt)->None:
        self.bounce()
        self.position += self.velocity * dt * self.speed_mod

    def warp(self) -> None: # checks if they leave the screen and teleports them to the other side of the screen
        border_x1 = 0 - self.radius
        border_x2 = SCREEN_WIDTH + self.radius
        border_y1 = 0 - self.radius
        border_y2 = SCREEN_HEIGHT + self.radius
        vector = self.velocity

        if self.position.x <= border_x1 and vector[0] < 0:
            #print("Warp X-")
            self.position.x = border_x2 -10
        if self.position.x >= border_x2 and self.velocity[0] > 0:
            #print("Warp X+")
            self.position.x = border_x1 +10
        
        if self.position.y <= border_y1 and self.velocity[1] < 0:
            #print("Warp Y-")
            self.position.y = border_y2 -10
        
        if self.position.y >= border_y2 and self.velocity[1] > 0:
            #print("Warp Y+")
            self.position.y = border_y1 +10
        

    def bounce(self)-> None: # checks if an astriod is leaving the screen and bounces it back in 
        border_x1 = 0 + self.radius
        border_x2 = SCREEN_WIDTH - self.radius
        border_y1 = 0 + self.radius
        border_y2 = SCREEN_HEIGHT - self.radius
        
        if self.position.x <= border_x1 and self.velocity.x < 0:
            self.position.x = border_x1
            self.vel_x_flip()

        if self.position.x >= border_x2 and self.velocity.x > 0:
            self.position.x = border_x2
            self.vel_x_flip()

        if self.position.y <= border_y1 and self.velocity.y < 0:
            self.position.y = border_y1
            self.vel_y_flip()

        if self.position.y >= border_y2 and self.velocity.y > 0:
            self.position.y = border_y2
            self.vel_y_flip()


    def vel_y_flip(self) -> None:
        Y_velocity = self.velocity.y # writes the y velocity in parameter
        flipe_y = Y_velocity * -1   # flips the +/- of the velocity
        self.velocity.y = flipe_y   #writes the velocity in self.vector

    def vel_x_flip(self) -> None:
        x_velocity = self.velocity.x # writes the x velocity in parameter
        fliped_x = x_velocity * -1 # flips the +/- of the velocity
        self.velocity.x = fliped_x #writes the velocity in self.vector


    # checks if the Astriod is bigger than the Min_radius if TRUE creates 2 new faster ones at radom angels
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 1 #retruns 1 for the Kill score
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        rotated_velocity_1 = self.velocity.rotate(angle)
        rotated_velocity_2 = self.velocity.rotate(-angle)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        new_astriod_1 = Asteroid(self.position.x, self.position.y ,new_rad)
        new_astriod_2 = Asteroid(self.position.x, self.position.y, new_rad)
        new_astriod_1.velocity = rotated_velocity_1 * 1.2
        new_astriod_2.velocity = rotated_velocity_2 * 1.2
        return 0 # returns 0 for the kill score