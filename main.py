"""
Asteroids Game - Main Module

A classic asteroids arcade game implementation using Pygame.
The player controls a spaceship, shoots asteroids, and avoids collisions.
"""

import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    """Initialize and run the main game loop."""
    # Initialize Pygame and create game window
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Setup game clock and delta time
    game_clock = pygame.time.Clock()
    dt = 0

    # Create sprite groups for game objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Assign containers to sprite classes
    Shot.containers = (shots, updatable, drawable)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)

    # Initialize game objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    # Main game loop
    while True:
        log_state()

        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Render
        screen.fill((0, 0, 0))
        for drawable_sprite in drawable:
            drawable_sprite.draw(screen)
        pygame.display.flip()

        # Update game state
        dt = game_clock.tick(60) / 1000
        updatable.update(dt)

        # Check collisions
        for asteroid in asteroids:
            if player.collide_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collide_with(asteroid):
                    asteroid.split()
                    shot.kill()
                    log_event("asteroid_shot")


if __name__ == "__main__":
    main()
