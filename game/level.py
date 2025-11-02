
# level.py
import pygame, json, os
from grid import Grid
from player import Player
from ghost import Ghost
from ghost_ai import GhostController
from settings import TILE_SIZE, LOGICAL_WIDTH, LOGICAL_HEIGHT, HUD_HEIGHT, BLUE_NEON, BLACK, YELLOW
from settings import UP, DOWN, LEFT, RIGHT

class Level:
    def __init__(self, data_dir):
        with open(os.path.join(data_dir, "level_map.txt"), "r", encoding="utf-8") as f:
            lines = f.readlines()
        with open(os.path.join(data_dir, "config.json"), "r", encoding="utf-8") as f:
            self.config = json.load(f)

        self.grid = Grid(lines)
        ps = self.grid.player_spawn or (14,23)
        self.player = Player(ps[0], ps[1], speed=6.0/8.0)  # tiles/s

        # Ghosts
        spawns = self.grid.ghost_spawns
        self.ghosts = [
            Ghost(*(spawns.get('B',(14,11))), 5.5/8.0, 'B'),
            Ghost(*(spawns.get('K',(14,14))), 5.3/8.0, 'K'),
            Ghost(*(spawns.get('I',(12,14))), 5.3/8.0, 'I'),
            Ghost(*(spawns.get('C',(16,14))), 5.0/8.0, 'C'),
        ]
        for g in self.ghosts: g.dir = LEFT

        self.ai = GhostController(self.grid, self.ghosts, self.player, self.config)

        self.score = 0
        self.high = 0
        self.lives = self.config.get("lives", 3)
        self.level = 1
        self.state = "start"  # start, playing, death, gameover, nextlevel
        self.timer = 0.0
        self.dot_chain = 0  # for frightened ghost chain points

    def draw_walls(self, surf):
        # Simple neon walls: draw rectangles around '#' cells
        for y in range(self.grid.h):
            for x in range(self.grid.w):
                if self.grid.cell(x,y).char == '#':
                    rx = x*TILE_SIZE
                    ry = HUD_HEIGHT + y*TILE_SIZE
                    pygame.draw.rect(surf, BLUE_NEON, (rx, ry, TILE_SIZE, TILE_SIZE), 1)

    def update(self, dt, audio):
        if self.state == "start":
            self.timer += dt
            if self.timer > 1.0:
                self.state = "playing"
                audio.play('start')
        elif self.state == "playing":
            eaten = self.player.update(dt, self.grid)
            if eaten == 'dot':
                self.score += 10
                audio.play('dot')
            elif eaten == 'power':
                self.score += 50
                self.dot_chain = 0
                self.ai.trigger_frightened()
                audio.play('power')

            # update ghosts AI and movement
            self.ai.update(dt)
            self.ai.decide_directions(forbid_reverse=True)
            for g in self.ghosts:
                g.update_grid_move(dt, self.grid, can_pass_doors=True)

            # collisions
            for g in self.ghosts:
                if g.tx == self.player.tx and g.ty == self.player.ty:
                    if g.frightened and not g.eyes_only:
                        # eat ghost
                        pts = (200, 400, 800, 1600)[min(self.dot_chain,3)]
                        self.score += pts
                        self.dot_chain += 1
                        g.eyes_only = True
                        audio.play('eat')
                    elif not g.eyes_only:
                        # player death
                        self.lives -= 1
                        audio.play('death')
                        if self.lives <= 0:
                            self.state = "gameover"
                        else:
                            self.state = "death"
                            self.timer = 0

            # ghost recovering from eyes mode
            for g in self.ghosts:
                if g.eyes_only:
                    # when eyes reach house, regenerate (simplified)
                    # approximate house area around (14,14)
                    if abs(g.tx-14)<=1 and abs(g.ty-14)<=1:
                        g.eyes_only = False

            # check level completion
            if self.grid.remaining_dots() == 0:
                self.level += 1
                self.ai.set_phase_for_level(self.level)
                self.state = "nextlevel"
                self.timer = 0
        elif self.state == "death":
            self.timer += dt
            if self.timer > 1.0:
                # reset positions
                ps = self.grid.player_spawn or (14,23)
                self.player.tx, self.player.ty = ps
                self.player.dir = LEFT
                for g in self.ghosts:
                    g.tx, g.ty = self.grid.ghost_spawns.get(g.gid,(14,14))
                    g.dir = LEFT
                    g.frightened = False
                    g.eyes_only = False
                self.state = "playing"
        elif self.state == "nextlevel":
            self.timer += dt
            if self.timer > 1.0:
                # reload level map (keep same map) and continue
                self.state = "playing"
        elif self.state == "gameover":
            pass

    def draw(self, surf):
        surf.fill((0,0,0))
        self.draw_walls(surf)
        # Draw dots/powers
        for y in range(self.grid.h):
            for x in range(self.grid.w):
                c = self.grid.cell(x,y).char
                rx = x*TILE_SIZE + TILE_SIZE//2
                ry = HUD_HEIGHT + y*TILE_SIZE + TILE_SIZE//2
                if c == '.':
                    pygame.draw.circle(surf, (255,255,0), (rx,ry), 1)
                elif c == 'o':
                    pygame.draw.circle(surf, (255,255,255), (rx,ry), 3)

        # Draw ghosts
        for g in self.ghosts:
            px, py = self.grid.tile_to_pixel_center(g.tx, g.ty)
            g.draw(surf, px, py)

        # Draw player
        px, py = self.grid.tile_to_pixel_center(self.player.tx, self.player.ty)
        self.player.draw(surf, px, py, (255,208,0))
