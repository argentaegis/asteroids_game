import random

import pygame
from logger import log_event

from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape

class Asteroid(CircleShape):
  def __init__(self, x, y, radius):
    super().__init__(x, y, radius)
    self.rotation = 0
    self.x = x
    self.y = y
    self.radius = radius


  def rotate(self, dt):
    pass

  def move(self, dt):
    pass
  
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
    if self.radius < ASTEROID_MIN_RADIUS:
      return
    
    log_event("asteroid_split")
    new_angle = random.uniform(20, 50)
    new_vector_1 = self.velocity.rotate(new_angle)
    new_vector_2 = self.velocity.rotate(-1 * new_angle)
    new_radius = self.radius - ASTEROID_MIN_RADIUS

    new_astroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
    new_astroid_1.velocity = new_vector_1 * 1.2

    new_astroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
    new_astroid_2.velocity = new_vector_2 * 1.2
