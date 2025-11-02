
# pathfinding.py
from typing import Tuple
from settings import UP, LEFT, DOWN, RIGHT, DIR_VECTORS, TIE_BREAK_ORDER

def next_dir_for_target(tx:int, ty:int, px:int, py:int, grid, forbid_reverse:bool, cur_dir:int)->int:
    """Choose next direction at an intersection to minimize Euclidean distance to (tx,ty)."""
    best_dir = cur_dir
    best_score = 1e9
    for d in TIE_BREAK_ORDER:
        if forbid_reverse and is_reverse(cur_dir, d):
            continue
        vx, vy = DIR_VECTORS[d]
        nx, ny = px + vx, py + vy
        if grid.is_wall(nx, ny) or grid.is_door(nx, ny):  # door blocks player; ghosts can decide elsewhere
            continue
        score = (tx-nx)**2 + (ty-ny)**2
        if score < best_score:
            best_score = score
            best_dir = d
    return best_dir

def is_reverse(a:int, b:int)->bool:
    return (a==UP and b==DOWN) or (a==DOWN and b==UP) or (a==LEFT and b==RIGHT) or (a==RIGHT and b==LEFT)
