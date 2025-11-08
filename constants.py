"""
Game Constants

Centralized configuration for game parameters including screen size,
asteroid properties, player characteristics, and shot behavior.
"""

# Screen dimensions
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

# Asteroid configuration
ASTEROID_MIN_RADIUS = 20
ASTEROID_KINDS = 3
ASTEROID_SPAWN_RATE = 0.8  # Seconds between spawns
ASTEROID_MAX_RADIUS = ASTEROID_MIN_RADIUS * ASTEROID_KINDS

# Player configuration
PLAYER_RADIUS = 20
PLAYER_TURN_SPEED = 300  # Degrees per second
PLAYER_SPEED = 200  # Pixels per second
PLAYER_SHOOT_COOLDOWN = 0.3  # Seconds between shots

# Shot configuration
SHOT_RADIUS = 5
PLAYER_SHOOT_SPEED = 500  # Pixels per second
