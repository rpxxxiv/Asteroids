import pygame
from asteroid import Asteroid
import constants
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()    
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)   
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)      
    AsteroidField.containers = (updatable)

    asteroid_field = AsteroidField()
    # create the player in the center of the screen
    x = constants.SCREEN_WIDTH / 2
    y = constants.SCREEN_HEIGHT / 2
    player = Player(x, y)


    while True:
        log_state()
        for event in pygame.event.get():            
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        screen.fill((0, 0, 0))  # Clear the screen with black
        log_state()  # Log the current state of the game
        dt = clock.get_time() / 1000.0  # Convert milliseconds to seconds

        # for sprite in updatable:
        #     sprite.update(dt)
        updatable.update(dt)  # Update all sprites in the updatable group
        for sprite in drawable:
            sprite.draw(screen)

        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                # Handle collision (e.g., end game, reduce health, etc.)
                sys.exit()
            
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()  # Remove the asteroid
                    shot.kill()  # Remove the shot
                    break  # Exit the loop to avoid checking other shots for this asteroid

        pygame.display.flip()  # Update the display with the new frame
        clock.tick(60)  # Limit the frame rate to 60 FPS
        # player.draw(screen)  # Draw the player on the screen
        # pygame.display.flip()  # Update the display


if __name__ == "__main__":
    main()
