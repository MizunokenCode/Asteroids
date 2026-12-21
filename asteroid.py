import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random




class Asteroid(CircleShape):
    def __init__(self, x:float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        color_index = random.randint(0,len(POSSIBLE_COLORS)-1)
        self.color = POSSIBLE_COLORS[color_index]
        self.speed_mod = POSSIBLE_SPEED_MODIFIER[color_index]

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, self.color, self.position, self.radius, LINE_WIDTH)

    def update(self, dt)->None:
        self.position += self.velocity * dt * self.speed_mod

    # checks if the Astriod is bigger than the Min_radius if TRUE creates 2 new faster ones at radom angels
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        rotated_velocity_1 = self.velocity.rotate(angle)
        rotated_velocity_2 = self.velocity.rotate(-angle)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        new_astriod_1 = Asteroid(self.position.x, self.position.y ,new_rad)
        new_astriod_2 = Asteroid(self.position.x, self.position.y, new_rad)
        new_astriod_1.velocity = rotated_velocity_1 * 1.2
        new_astriod_2.velocity = rotated_velocity_2 * 1.2