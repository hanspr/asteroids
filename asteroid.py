import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self,x, y, radius):
        super().__init__(x , y, radius)
        self.x = x
        self.y = y

    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,2)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        ang = random.uniform(20,50)
        pos1 = self.velocity.rotate(ang)
        pos2 = self.velocity.rotate(-ang)
        r = self.radius - ASTEROID_MIN_RADIUS
        ast1 = Asteroid(self.position.x,self.position.y,r)
        ast2 = Asteroid(self.position.x,self.position.y,r)
        ast1.velocity = pos1 * 1.2
        ast2.velocity = pos2 * 1.2
