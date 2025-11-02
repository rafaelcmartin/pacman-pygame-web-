
# ghost.py
import pygame
from entity import Entity
from settings import TILE_SIZE, RED, PINK, CYAN, ORANGE, WHITE

GHOST_COLORS = {
    'B': RED,
    'K': PINK,
    'I': CYAN,
    'C': ORANGE,
}

class Ghost(Entity):
    def __init__(self, tx, ty, speed, gid):
        super().__init__(tx, ty, speed)
        self.gid = gid  # 'B','K','I','C'
        self.frightened = False
        self.eyes_only = False
        self.flash = False

    def draw(self, surf, px, py):
        r = TILE_SIZE//2 - 1
        body_color = (50,50,200) if self.frightened and not self.flash else GHOST_COLORS.get(self.gid, (255,255,255))
        if self.eyes_only:
            body_color = (255,255,255)
        pygame.draw.circle(surf, body_color, (int(px), int(py)), r)
        # eyes
        pygame.draw.circle(surf, (0,0,255), (int(px-2), int(py-2)), 2)
        pygame.draw.circle(surf, (0,0,255), (int(px+2), int(py-2)), 2)
