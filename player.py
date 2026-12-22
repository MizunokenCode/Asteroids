import pygame
from circleshape import CircleShape
from constants import *
from shot import Shot

class Player(CircleShape):
    def __init__(self, x:float, y:float):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation: float = 0.0
        self.shoot_timer = 0.0
        self.revies = PLAYER_REVIVES
    
    def triangle(self) -> list[pygame.Vector2]: # calculates the 3 points needed to draw the triangle
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen): # draws the triangle when called
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt): #adds the PLAYER_TURN_SPEED * dt (Frames /1000) to self.rotation
        self.rotation = self.rotation + (PLAYER_TURN_SPEED * dt)

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed() # the pressed key is stored in keys

        self.shoot_timer -= dt #reduced the shoot cool down by the frame time
        
        if keys[pygame.K_LEFT]: # if the LEFT key is pressed rotate left
            self.rotate(-dt)

        if keys[pygame.K_a]: # if the a key is pressed rotate left
            self.rotate(-dt)
        
        if keys[pygame.K_RIGHT]: # if the RIGHT key is presse rotate right
             self.rotate(dt)

        if keys[pygame.K_d]: # if the d key is presse rotate right
            self.rotate(dt)
        
        if keys[pygame.K_UP]: # if UP is pressed call .move() to move forward 
            self.move(dt)

        if keys[pygame.K_w]: # if w is pressed call .move() to move forward 
            self.move(dt)

        if keys[pygame.K_DOWN]: # if DOWN is pressed call .move() with -dt so the movement is backwards
            self.move(-dt)

        if keys[pygame.K_s]: # if s is pressed call .move() with -dt so the movement is backwards
            self.move(-dt)

        if keys[pygame.K_SPACE]: # if space is pressed call .shoot()
            self.shoot()
        
        if keys[pygame.K_x]: # if x is pressed call .shoot()
            self.shoot()

    def move(self, dt) -> None:
        unit_vector = pygame.Vector2(0, 1) # calls a vector
        rotated_vector= unit_vector.rotate(self.rotation) # rotates the vector to the player rotation
        rotated_vector_with_speed = rotated_vector * PLAYER_SPEED * dt # adds the player speed to the rotated vector
        self.position += rotated_vector_with_speed # adds the end vector to player position
        
        
        if self.position.x > SCREEN_WIDTH:
            self.position.x = SCREEN_WIDTH
        if self.position.x < 0:
            self.position.x = 0
        if self.position.y > SCREEN_HEIGHT:
            self.position.y = SCREEN_HEIGHT
        if self.position.y < 0:
            self.position.y = 0

    def shoot(self):
       if self.shoot_timer > 0:
           return
       self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
       shot = Shot(self.position.x , self.position.y)
       unit_vector = pygame.Vector2(0,1)
       rotated_vector = unit_vector.rotate(self.rotation)
       shot.velocity= rotated_vector * PLAYER_SHOOT_SPEED

    def revive(self) -> int:
        if self.revies > 0:
            self.shoot_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
            self.revies -= 1
            self.position.x = SCREEN_WIDTH /2
            self.position.y = SCREEN_HEIGHT /2
            return 1
        return 0