
# player.py
import pygame
from entity import Entity
from settings import KEY_TO_DIR, DIR_VECTORS, TILE_SIZE
from pathfinding import is_reverse

class Player(Entity):
    def __init__(self, tx, ty, speed):
        super().__init__(tx, ty, speed)
        self.buffer_dir = None
        self.dir = None
        self.alive = True
        self.mouth_phase = 0.0

    def handle_input(self, keys):
        for key, d in KEY_TO_DIR.items():
            if keys[key]:
                self.buffer_dir = d

    def try_turn(self, grid):
        if self.buffer_dir is None: 
            return
        # try new direction if the tile ahead is free (not wall/door)
        vx, vy = DIR_VECTORS[self.buffer_dir]
        nx, ny = self.tx + vx, self.ty + vy
        if not grid.is_wall(nx, ny):
            self.dir = self.buffer_dir
            self.buffer_dir = None

    def update(self, dt, grid):
        self.try_turn(grid)
        # move
        self.update_grid_move(dt, grid, can_pass_doors=False)
        # eating
        eaten = grid.eat(self.tx, self.ty)
        # mouth animation
        self.mouth_phase = (self.mouth_phase + dt * 6.0) % 6.283

        return eaten  # 'dot','power','none'

    def draw(self, surf, px, py, color):
        # simple wedge mouth animation
        import math
        r = TILE_SIZE//2 - 1
        angle = (math.sin(self.mouth_phase)*0.3 + 0.5) * math.pi * 0.6
        start = -angle/2
        end = angle/2
        # direction rotation
        rot = {None:0,0:-90,1:180,2:90,3:0}[self.dir if self.dir is not None else 3]
        # draw a filled circle and a triangle cutout: approximate by arcs
        pygame.draw.circle(surf, color, (int(px), int(py)), r)
        # cut mouth by drawing a black polygon
        mx = math.cos(math.radians(rot))*1
        my = math.sin(math.radians(rot))*1
        # mouth polygon points
        mouth = []
        for t in (start, end):
            a = math.radians(rot) + t
            mouth.append((px + math.cos(a)*r, py + math.sin(a)*r))
        mouth.append((px,py))
        pygame.draw.polygon(surf, (0,0,0), mouth)
