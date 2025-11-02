
# grid.py
from __future__ import annotations
from dataclasses import dataclass
from typing import List, Tuple, Optional
from settings import TILE_SIZE, LOGICAL_WIDTH, LOGICAL_HEIGHT, HUD_HEIGHT

@dataclass
class Cell:
    x: int
    y: int
    char: str

class Grid:
    def __init__(self, lines: List[str]):
        self.lines = [line.rstrip("\n") for line in lines if line.strip("\n")!=""]
        self.h = len(self.lines)
        self.w = max(len(l) for l in self.lines) if self.lines else 0
        self._cells = [[Cell(x,y, self.lines[y][x] if x<len(self.lines[y]) else ' ')
                        for x in range(self.w)] for y in range(self.h)]
        self._find_specials()

    def _find_specials(self):
        self.player_spawn = None
        self.ghost_spawns = {}
        self.tunnels = []
        for y,row in enumerate(self._cells):
            for x,cell in enumerate(row):
                if cell.char == 'P':
                    self.player_spawn = (x,y)
                elif cell.char in ('B','K','I','C'):
                    self.ghost_spawns[cell.char] = (x,y)
                elif cell.char == 'T':
                    self.tunnels.append((x,y))

    def in_bounds(self, tx:int, ty:int)->bool:
        return 0<=tx<self.w and 0<=ty<self.h

    def cell(self, tx:int, ty:int)->Cell:
        return self._cells[ty][tx]

    def is_wall(self, tx:int, ty:int)->bool:
        if not self.in_bounds(tx,ty): return True
        return self._cells[ty][tx].char == '#'

    def is_door(self, tx:int, ty:int)->bool:
        return self.in_bounds(tx,ty) and self._cells[ty][tx].char == 'G'

    def is_house(self, tx:int, ty:int)->bool:
        return self.in_bounds(tx,ty) and self._cells[ty][tx].char in ('H','G')

    def is_dot(self, tx:int, ty:int)->bool:
        return self.in_bounds(tx,ty) and self._cells[ty][tx].char == '.'

    def is_power(self, tx:int, ty:int)->bool:
        return self.in_bounds(tx,ty) and self._cells[ty][tx].char == 'o'

    def eat(self, tx:int, ty:int)->str:
        """Return 'dot','power','none' and clear the cell if dot/power."""
        if not self.in_bounds(tx,ty): return 'none'
        c = self._cells[ty][tx].char
        if c == '.':
            self._cells[ty][tx].char = ' '
            return 'dot'
        if c == 'o':
            self._cells[ty][tx].char = ' '
            return 'power'
        return 'none'

    def remaining_dots(self)->int:
        return sum(1 for row in self._cells for c in row if c.char in ('.','o'))

    def pixel_to_tile(self, px:int, py:int)->Tuple[int,int]:
        return px//TILE_SIZE, (py-HUD_HEIGHT)//TILE_SIZE

    def tile_to_pixel_center(self, tx:int, ty:int)->Tuple[int,int]:
        px = tx*TILE_SIZE + TILE_SIZE//2
        py = HUD_HEIGHT + ty*TILE_SIZE + TILE_SIZE//2
        return px, py
