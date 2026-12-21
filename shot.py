from constants import *
from circleshape import CircleShape
import pygame

class Shot(CircleShape):
    def __init__(slef, x:float, y:float,):
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt)->None:
        self.position += self.velocity * dt