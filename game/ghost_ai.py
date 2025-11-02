
# ghost_ai.py
from typing import Tuple
from settings import UP, LEFT, DOWN, RIGHT, DIR_VECTORS
from pathfinding import next_dir_for_target, is_reverse

def target_for_ghost(kind:str, player_pos:Tuple[int,int], player_dir:int, blinky_pos:Tuple[int,int])->Tuple[int,int]:
    px, py = player_pos
    if kind == 'B':  # Blinky
        return (px, py)
    if kind == 'K':  # Pinky: 4 tiles ahead
        vx, vy = DIR_VECTORS[player_dir] if player_dir is not None else (0,0)
        return (px + 4*vx, py + 4*vy)
    if kind == 'I':  # Inky: vector trick (2 ahead of player to Blinky)
        vx, vy = DIR_VECTORS[player_dir] if player_dir is not None else (0,0)
        ax, ay = (px + 2*vx, py + 2*vy)
        bx, by = blinky_pos
        tx, ty = (ax + (ax - bx), ay + (ay - by))
        return (tx, ty)
    if kind == 'C':  # Clyde: if far, chase; if near, corner (0, bottom-right approximated)
        bx, by = player_pos
        cx, cy = blinky_pos
        dx = px - bx; dy = py - by
        dist2 = (px - bx)**2 + (py - by)**2
        if dist2 > 64:  # > 8 tiles
            return (px, py)
        else:
            return (1, 28)  # corner-ish
    return player_pos

class GhostController:
    def __init__(self, grid, ghosts, player, config):
        self.grid = grid
        self.ghosts = ghosts
        self.player = player
        self.mode = 'scatter'  # scatter/chase/frightened
        self.mode_timer = 0.0
        self.level = 1
        self.schedule = config["scatter_chase_schedule"]
        self.fr_seconds_by_level = config["frightened_seconds_by_level"]
        self.phase_index = 0
        self.current_phase = None
        self.set_phase_for_level(1)
        self.frightened_timer = 0.0

    def set_phase_for_level(self, level:int):
        self.level = level
        if level == 1: seq = self.schedule["1"]
        elif 2<=level<=4: seq = self.schedule["2-4"]
        else: seq = self.schedule["5+"]
        self.seq = seq
        self.phase_index = 0
        self._enter_phase(self.seq[0][0], self.seq[0][1])

    def _enter_phase(self, mode, duration):
        self.mode = mode
        self.mode_timer = 0.0
        self.current_phase = (mode, duration)
        # on mode switch, ghosts reverse allowed (handled in main loop decision)

    def update(self, dt):
        if self.mode != 'frightened':
            mode, dur = self.current_phase
            if dur >= 0:
                self.mode_timer += dt
                if self.mode_timer >= dur:
                    # advance phase
                    self.phase_index += 1
                    if self.phase_index >= len(self.seq):
                        self.phase_index = len(self.seq)-1  # last is chase -1
                    mode, dur = self.seq[self.phase_index]
                    self._enter_phase(mode, dur)
        else:
            self.frightened_timer -= dt
            if self.frightened_timer <= 0:
                # end frightened -> revert to scatter/chase sequence (no reset)
                if self.current_phase is None:
                    self.set_phase_for_level(self.level)
                else:
                    self.mode = self.current_phase[0]

    def trigger_frightened(self):
        # set frightened duration from level table
        idx = min(self.level-1, len(self.fr_seconds_by_level)-1)
        self.frightened_timer = self.fr_seconds_by_level[idx]
        self.mode = 'frightened'

    def decide_directions(self, forbid_reverse=True):
        # determine Blinky pos first
        b = next(g for g in self.ghosts if g.gid=='B')
        blinky_pos = (b.tx, b.ty)
        ppos = (self.player.tx, self.player.ty)
        pdir = self.player.dir

        for g in self.ghosts:
            if self.mode == 'frightened':
                g.frightened = True
                g.flash = (self.frightened_timer <= 1.5)
                # random-ish: pick direction minimizing distance to opposite of player
                # here we simply choose direction that increases distance to player
                best_dir = g.dir
                best_score = -1e9
                for d in (0,1,2,3):
                    if forbid_reverse and g.dir is not None and ((d+2)%4 == g.dir):
                        continue
                    # compute nx,ny
                    from settings import DIR_VECTORS
                    vx, vy = DIR_VECTORS[d]
                    nx, ny = g.tx + vx, g.ty + vy
                    if self.grid.is_wall(nx, ny) or self.grid.is_door(nx, ny):
                        continue
                    score = (nx-ppos[0])**2 + (ny-ppos[1])**2
                    if score > best_score:
                        best_score = score
                        best_dir = d
                g.dir = best_dir
            else:
                g.frightened = False
                g.flash = False
                # choose target
                if self.mode == 'scatter':
                    target = {'B':(26,1),'K':(1,1),'I':(26,28),'C':(1,28)}.get(g.gid,(1,1))
                else:  # chase
                    target = target_for_ghost(g.gid, ppos, pdir, blinky_pos)
                g.dir = next_dir_for_target(target[0], target[1], g.tx, g.ty, self.grid, forbid_reverse, g.dir if g.dir is not None else 3)
