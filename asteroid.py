from random import uniform

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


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
        log_event("asteroid_split")
        new_angle = uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS


        new_astroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        new_astroid_1.velocity = self.velocity.rotate(new_angle) * 1.2
        new_astroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
        new_astroid_2.velocity = self.velocity.rotate(-new_angle) *1.2
        return [new_astroid_1, new_astroid_2]