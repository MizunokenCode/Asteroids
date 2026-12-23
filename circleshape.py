import pygame
from constants import *


# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, radius: float) -> None:
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(*self.containers)
        else:
            super().__init__()

        self.position: pygame.Vector2 = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen: pygame.Surface) -> None:
        # must override
        pass

    def update(self, dt: float) -> None:
        # must override
        pass

    def collides_with(self, other)->bool: # detects collision
        self_r = self.radius
        other_r = other.radius
        min_distance = self_r + other_r
        distance = self.position.distance_to(other.position)
        return distance <= min_distance
    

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
