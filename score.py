import pygame
from constants import *



class board():

    def __init__(self):        
        self.font = pygame.font.SysFont(FONT, FONT_SIZE)
        self.color = FONT_COLOR
        self.rendered = None


    def render(self) -> str:
        pass

    def print(self,screen):
        screen.blit(self.rendered, self.location)
    
    


class HitScore(board):
    def __init__(self):
        super().__init__()
        self.location = HIT_SCORE_LOCATION
        self.hit = 0

    def render(self):
        self.rendered = self.font.render(f"Hit's: {self.hit}", True ,self.color)
    
    def add(self):
        self.hit += 1

class KillScore(board):
    def __init__(self):
        super().__init__()
        self.location = KILL_SCORE_LOCATION
        self.kill = 0
    
    def render(self):
        self.rendered = self.font.render(f"Kill's: {self.kill}", True ,self.color)
    