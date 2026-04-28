import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
import sys
from shot import Shot
def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

   
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    Shot.containers = (shots, updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

       
        updatable.update(dt)

        updatable.update(dt)

        for asteroid in asteroids:
         for shot in shots:
          if asteroid.collieds_with(shot):
            log_event("asteroid_shot")
            asteroid.split()
            shot.kill()

        for asteroid in asteroids:
          distance = asteroid.position.distance_to(player.position)
          if distance < asteroid.radius + player.radius:
            log_event("player_hit")
            print("Game over!")
            sys.exit()


        screen.fill("black")

        
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()
        
       
        dt = clock.tick(60) / 1000
        log_state()

if __name__ == "__main__":
        main()