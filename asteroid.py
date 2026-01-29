import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            asteroid_01_velocity = self.velocity.rotate(random_angle)
            asteroid_02_velocity = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid_01 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid_02 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid_01.velocity = asteroid_01_velocity * 1.2
            asteroid_02.velocity = asteroid_02_velocity * 1.2
