import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, color = "white", center = self.position, radius = self.radius, width = 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        split_ang = random.uniform(20, 50)
        pos_ang = self.velocity.rotate(split_ang)
        neg_ang = self.velocity.rotate(-split_ang)
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        new_ast1 = Asteroid(self.position.x, self.position.y, new_rad)
        new_ast2 = Asteroid(self.position.x, self.position.y, new_rad)
        new_ast1.velocity = pos_ang * 1.2
        new_ast2.velocity = neg_ang * 1.2





