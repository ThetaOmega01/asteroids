# Asteroids

A classic arcade-style asteroids game built with Python and Pygame.

## Installation

Requires `uv`:

```bash
uv sync
uv run main.py
```

## Controls

- **A / D** - Rotate left/right
- **W / S** - Thrust forward / backward
- **SPACE** - Shoot

## Game Mechanics

- Asteroids spawn at screen edges and split into smaller pieces when shot
- Player starts at center and can rotate, thrust, and shoot
- Game ends on collision with asteroid
- Game state and events are logged to `game_state.jsonl` and `game_events.jsonl`

## Configuration

Adjust game parameters in `constants.py`:
- Screen: 1280x720
- Player: 200 px/s speed, 300°/s turn speed, 0.3s shoot cooldown
- Asteroids: 3 sizes, spawn every 0.8s
- Shots: 500 px/s speed

## Project Structure

```
main.py              # Game loop
player.py            # Player spaceship
asteroid.py          # Asteroid logic
asteroidfield.py     # Spawning system
shot.py              # Projectiles
circleshape.py       # Base collision class
constants.py         # Game settings
logger.py            # Analytics logging
```
