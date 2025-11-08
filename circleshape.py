"""
CircleShape - Base Class for Game Objects

Provides a base class for circular game objects with collision detection.
"""

import pygame


class CircleShape(pygame.sprite.Sprite):
    """Base class for circular game objects with position, velocity, and collision detection."""

    def __init__(self, x, y, radius):
        """
        Initialize a circular game object.

        Args:
            x: Initial x-coordinate
            y: Initial y-coordinate
            radius: Circle radius for rendering and collision detection
        """
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        """Draw the object on screen. Must be overridden by subclasses."""
        pass

    def update(self, dt):
        """Update object state. Must be overridden by subclasses."""
        pass

    def collide_with(self, other):
        """
        Check collision with another CircleShape object.

        Args:
            other: Another CircleShape object

        Returns:
            True if objects are colliding, False otherwise
        """
        distance = self.position.distance_to(other.position)
        return distance < (self.radius + other.radius)
