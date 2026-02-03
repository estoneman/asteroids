import math
import pygame
from pygame import font
import sys

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, drawable, updatable)
    AsteroidField.containers = updatable
    AsteroidField()

    Player.containers = (drawable, updatable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    Shot.containers = (shots, drawable, updatable)

    collision_cooldown = 0
    lives = 3
    while True:
        if lives <= 0:
            print("Game over!")
            sys.exit(0)

        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        for a in asteroids:
            collides = a.collides_with(player)
            if collides and collision_cooldown <= 0:
                lives -= 1
                collision_cooldown = 1.0
                log_event("player_hit")
            for s in shots:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    s.kill()
                    a.split()

        screen.fill("black")

        # add life count
        font_path = font.match_font(font.get_default_font())
        font_obj = font.Font(font_path, size=math.floor(SCREEN_HEIGHT / 12))
        font_surface = font_obj.render(f"lives: {lives}", True, "white")
        screen.blit(font_surface, (0, 0))

        for d in drawable:
            d.draw(screen)

        pygame.display.flip()

        dt = clock.tick(60) / 1000

        collision_cooldown -= dt


if __name__ == "__main__":
    main()
