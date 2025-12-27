import pygame
import random

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import *

class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    
    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH
        )

    def update(self, dt):
        self.position += self.velocity * dt


    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        new_angle = random.uniform(20, 50)
        new_velocity_one = self.velocity.rotate(new_angle)
        new_velocity_two = self.velocity.rotate(-new_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroidOne = Asteroid(self.position.x, self.position.y, new_radius)
        asteroidOne.velocity = new_velocity_one * 1.2

        asteroidTwo = Asteroid(self.position.x, self.position.y, new_radius)
        asteroidTwo.velocity = new_velocity_two * 1.2

