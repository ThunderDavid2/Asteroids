from circleshape import CircleShape
import pygame
import random
from logger import log_event
from constants import *

class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle_rand = random.uniform(20,50)
            first_vel = self.velocity.rotate(angle_rand)
            second_vel = self.velocity.rotate(-angle_rand)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            first_ast = Asteroid(self.position.x, self.position.y, new_radius)
            second_ast = Asteroid(self.position.x, self.position.y, new_radius)
            first_ast.velocity = first_vel * 1.2
            second_ast.velocity = second_vel *1.2
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius , LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity*dt
