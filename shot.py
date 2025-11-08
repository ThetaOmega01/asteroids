"""
Shot - Projectile Module

Defines the projectile fired by the player's spaceship.
"""

import pygame

from circleshape import CircleShape
from constants import SHOT_RADIUS


class Shot(CircleShape):
    """A projectile fired by the player that travels in a straight line."""

    def __init__(self, x, y):
        """
        Initialize a shot.

        Args:
            x: Initial x-coordinate
            y: Initial y-coordinate
        """
        super().__init__(x, y, SHOT_RADIUS)

    def draw(self, screen):
        """Draw the shot as a small white circle."""
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, 2)

    def update(self, dt):
        """
        Update shot position based on velocity.

        Args:
            dt: Delta time in seconds since last update
        """
        self.position += self.velocity * dt
