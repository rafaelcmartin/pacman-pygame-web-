
# entity.py
from __future__ import annotations
from settings import TILE_SIZE, DIR_VECTORS, HUD_HEIGHT
from typing import Tuple

class Entity:
    def __init__(self, tx:int, ty:int, speed:float):
        self.tx = tx
        self.ty = ty
        self.subx = 0.0
        self.suby = 0.0
        self.dir = None
        self.speed = speed  # tiles per second

    def pixel_pos(self)->Tuple[float,float]:
        px = (self.tx + self.subx) * TILE_SIZE + TILE_SIZE/2
        py = HUD_HEIGHT + (self.ty + self.suby) * TILE_SIZE + TILE_SIZE/2
        return px, py

    def update_grid_move(self, dt:float, grid, can_pass_doors:bool=False):
        if self.dir is None:
            return
        vx, vy = DIR_VECTORS[self.dir]
        # move in sub-tile space
        step = self.speed * dt
        self.subx += vx * step
        self.suby += vy * step
        # handle tile crossing
        while self.subx <= -1 or self.subx >= 1 or self.suby <= -1 or self.suby >= 1:
            nx = self.tx + int(self.subx >= 1) - int(self.subx <= -1)
            ny = self.ty + int(self.suby >= 1) - int(self.suby <= -1)
            # check walls/doors
            if grid.is_wall(nx, ny) or (grid.is_door(nx, ny) and not can_pass_doors):
                # stop at boundary
                self.subx = 0.0
                self.suby = 0.0
                return
            # commit tile
            self.tx, self.ty = nx, ny
            # wrap tunnels (horizontal)
            if (self.ty, self.tx) and self.tx < 0:
                self.tx = grid.w - 1
            if self.tx >= grid.w:
                self.tx = 0
            # adjust remaining sub movement
            if self.subx >= 1: self.subx -= 1
            if self.subx <= -1: self.subx += 1
            if self.suby >= 1: self.suby -= 1
            if self.suby <= -1: self.suby += 1
