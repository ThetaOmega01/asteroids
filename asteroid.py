"""
Asteroid - Game Object Module

Defines asteroid behaviors
"""

import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    """An asteroid that moves through space and can split into smaller pieces."""

    def __init__(self, x, y, radius):
        """
        Initialize an asteroid.

        Args:
            x: Initial x-coordinate
            y: Initial y-coordinate
            radius: Asteroid radius (determines size/type)
        """
        super().__init__(x, y, radius)

    def draw(self, screen):
        """Draw the asteroid as a white circle outline."""
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, 2)

    def update(self, dt):
        """
        Update asteroid position based on velocity.

        Args:
            dt: Delta time in seconds since last update
        """
        self.position += self.velocity * dt

    def split(self):
        """
        Split asteroid into two smaller asteroids.

        Removes this asteroid and creates two smaller ones moving in different
        directions. Minimum-sized asteroids are simply destroyed.
        """
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        split_angle = random.uniform(20, 50)
        split1_velocity = self.velocity.rotate(split_angle) * 1.2
        split2_velocity = self.velocity.rotate(-split_angle) * 1.2
        split_radius = self.radius - ASTEROID_MIN_RADIUS

        split1 = Asteroid(self.position.x, self.position.y, split_radius)
        split2 = Asteroid(self.position.x, self.position.y, split_radius)
        split1.velocity = split1_velocity
        split2.velocity = split2_velocity
