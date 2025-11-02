
# settings.py
import pygame

# Logical resolution (classic Pac-Man is 224x288). We'll use 28x31 tiles for the maze area.
TILE_SIZE = 8
SCALE = 3
LOGICAL_WIDTH = 28 * TILE_SIZE
LOGICAL_HEIGHT = 36 * TILE_SIZE  # include HUD area
WINDOW_WIDTH = LOGICAL_WIDTH * SCALE
WINDOW_HEIGHT = LOGICAL_HEIGHT * SCALE
FPS = 60

# Colors
BLACK = (0,0,0)
WHITE = (255,255,255)
YELLOW = (255, 208, 0)
BLUE_NEON = (0, 102, 255)
PINK = (255, 153, 204)
RED = (255, 0, 0)
CYAN = (0, 255, 255)
ORANGE = (255, 153, 0)
GREY = (180, 180, 180)
NAVY = (8, 10, 40)

# Directions
UP, LEFT, DOWN, RIGHT = (0,1,2,3)
DIR_VECTORS = {
    UP: (0,-1),
    DOWN: (0,1),
    LEFT: (-1,0),
    RIGHT: (1,0),
}

# Tie-break direction order
TIE_BREAK_ORDER = [UP, LEFT, DOWN, RIGHT]

# HUD area (top)
HUD_HEIGHT = 3 * TILE_SIZE

# Controls
KEY_TO_DIR = {
    pygame.K_UP: UP,
    pygame.K_w: UP,
    pygame.K_LEFT: LEFT,
    pygame.K_a: LEFT,
    pygame.K_DOWN: DOWN,
    pygame.K_s: DOWN,
    pygame.K_RIGHT: RIGHT,
    pygame.K_d: RIGHT,
}
