from constants import *
from circleshape import CircleShape
import pygame

class Shot(CircleShape):
    def __init__(self, x:float, y:float,):
        super().__init__(x, y, SHOT_RADIUS)
        self.life_time = SHOT_LIFE_TIME

    def draw(self, screen) -> None:

        pygame.draw.circle(screen, "red", self.position, self.radius, LINE_WIDTH)

    def update(self, dt)->None:
        self.life_time -= dt
        if self.life_time <= 0:
            self.kill()
        self.bounce()
        self.position += self.velocity * dt