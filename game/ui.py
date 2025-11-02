
# ui.py
import pygame
from settings import WHITE, YELLOW, HUD_HEIGHT, TILE_SIZE

class UI:
    def __init__(self):
        self.font = pygame.font.SysFont("arial", 14)

    def draw_hud(self, surf, score, high_score, lives, level):
        text = f"SCORE {score:06d}   HIGH {high_score:06d}   LVL {level}"
        img = self.font.render(text, True, YELLOW)
        surf.blit(img, (4, 2))

        # lives icons
        for i in range(lives):
            x = 4 + i*(TILE_SIZE+2)
            pygame.draw.circle(surf, (255,208,0), (x, HUD_HEIGHT-10), 3)

    def draw_center_text(self, surf, msg):
        img = self.font.render(msg, True, WHITE)
        rect = img.get_rect(center=(surf.get_width()//2, surf.get_height()//2))
        surf.blit(img, rect)
