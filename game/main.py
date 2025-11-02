
# main.py
import sys, os, json, time
import pygame
from settings import WINDOW_WIDTH, WINDOW_HEIGHT, LOGICAL_WIDTH, LOGICAL_HEIGHT, FPS, NAVY, YELLOW
from settings import HUD_HEIGHT
from ui import UI
from level import Level
from audio import Audio

def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Pac-Style (Python/Pygame)")
    clock = pygame.time.Clock()
    ui = UI()
    audio = Audio()
    audio.load_basic()

    # Logical surface for scaling
    logical = pygame.Surface((LOGICAL_WIDTH, LOGICAL_HEIGHT))

    # Load level
    data_dir = os.path.join(os.path.dirname(__file__), "data")
    level = Level(data_dir)

    score = 0
    high = 0

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        level.player.handle_input(keys)

        level.update(dt, audio)
        level.draw(logical)
        ui.draw_hud(logical, level.score, level.high, level.lives, level.level)

        # scale to window
        pygame.transform.scale(logical, (WINDOW_WIDTH, WINDOW_HEIGHT), screen)
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
