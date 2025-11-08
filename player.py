"""
Player - Spaceship Module

Defines the player-controlled spaceship with movement, rotation, and shooting.
"""

import pygame

from circleshape import CircleShape
from constants import (
    PLAYER_RADIUS,
    PLAYER_SHOOT_COOLDOWN,
    PLAYER_SHOOT_SPEED,
    PLAYER_SPEED,
    PLAYER_TURN_SPEED,
)
from shot import Shot


class Player(CircleShape):
    """Player-controlled spaceship with movement, rotation, and shooting capabilities."""

    def __init__(self, x, y):
        """
        Initialize the player spaceship.

        Args:
            x: Initial x-coordinate
            y: Initial y-coordinate
        """
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0  # Rotation angle in degrees
        self.timer = 0  # Shoot cooldown timer

    def triangle(self):
        """
        Calculate triangle vertices for spaceship rendering.

        Returns:
            List of three Vector2 points forming the spaceship triangle
        """
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        """Draw the spaceship as a white triangle."""
        pygame.draw.polygon(screen, (255, 255, 255), self.triangle(), 2)

    def rotate(self, dt):
        """
        Rotate the spaceship.

        Args:
            dt: Delta time in seconds (negative for counter-clockwise)
        """
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        """
        Update player state based on keyboard input.

        Args:
            dt: Delta time in seconds since last update
        """
        self.timer -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def move(self, dt):
        """
        Move the spaceship forward or backward.

        Args:
            dt: Delta time in seconds (negative for backward)
        """
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * dt * PLAYER_SPEED

    def shoot(self):
        """
        Fire a shot in the direction the spaceship is facing.

        Respects cooldown timer to prevent rapid firing.
        """
        if self.timer > 0:
            return

        self.timer = PLAYER_SHOOT_COOLDOWN
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
