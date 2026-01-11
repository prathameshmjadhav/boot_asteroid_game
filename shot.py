from circleshape import CircleShape 
import pygame
from constants import LINE_WIDTH, SHOT_RADIUS

class Shot(CircleShape):
    def draw(self,screen):
        pygame.draw.circle(screen, "white", self.position, SHOT_RADIUS, LINE_WIDTH)
    def update(self,dt):
        self.position += self.velocity * dt
