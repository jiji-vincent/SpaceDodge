import pygame
import time
import random
pygame.font.init()

from pygame.examples.moveit import HEIGHT

# Creating game window
WIDTH, HEIGHT = 1000, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Dodge")

# Background Image
BG = pygame.transform.scale(pygame.image.load("bg.jpeg"), (WIDTH, HEIGHT))

# Player Character Dimensions
PLAYER_WIDTH = 40
PLAYER_HEIGHT = 60

PLAYER_VEL = 5

STAR_WIDTH = 10
STAR_HEIGHT = 20

STAR_VEL = 3

FONT = pygame.font.SysFont("comicsans", 30)

def draw(player, elapsed_time, stars):
    WIN.blit(BG, (0,0))

    time_text = FONT.render(f"Time: {round(elapsed_time)}s", 1, "white")
    """ TEXT | ANTIALIAS | COLOR """
    WIN.blit(time_text, (10, 10))

    # Drawing player
    pygame.draw.rect(WIN, "red", player)

    for star in stars:
        pygame.draw.rect(WIN, "white", star)

    pygame.display.update()

# Set Main Game Loop
def main():
    run = True

    # Character on screen
    player = pygame.Rect(200, HEIGHT - PLAYER_HEIGHT, PLAYER_WIDTH, PLAYER_HEIGHT)
    """Bottom of the player will be directly."""
    # Player movement speed
    clock = pygame.time.Clock()

    # Keeping track of time

    start_time = time.time()
    elapsed_time = 0

    # Adding projectiles
    star_add_increment = 2000
    star_count = 0

    stars = []
    hit  = False

    while run:

        star_count += clock.tick(60)
        elapsed_time = time.time() - start_time

        # Adding projectiles
        if star_count > star_add_increment:
            for _ in range(3):
                star_x = random.randint(0, WIDTH - STAR_WIDTH)
                star = pygame.Rect(star_x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT)
                stars.append(star)

            star_add_increment = max(200, star_add_increment - 50)
            star_count = 0

        for event in pygame.event.get():
            # Checks if the X button is pressed to close window.
            if event.type == pygame.QUIT:
                run = False
                break

        # Allowing player to move
        keys = pygame.key.get_pressed()
        """Checks if the player presses any keyboard keys."""
        if keys[pygame.K_LEFT] and player.x - PLAYER_VEL >= 0:
            player.x -= PLAYER_VEL
            """If the player presses the left arrow, the player moves left."""
        if keys[pygame.K_RIGHT] and player.x + PLAYER_VEL + player.width <= WIDTH:
            player.x += PLAYER_VEL
            """If the player presses the right arrow, the player moves right."""

        # Moving stars
        for star in stars[:]:
            star.y += STAR_VEL
            if star.y > HEIGHT:
                stars.remove(star)
            elif star.y + star.height >= player.y and star.colliderect(player):
                stars.remove(star)
                hit = True
                break

        # Handling losing the game
        if hit:
            lost_text = FONT.render("GAME OVER", 1, "white")
            WIN.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, HEIGHT/2 - lost_text.get_height()/2))
            pygame.display.update()
            pygame.time.delay(5000)
            break

        draw(player, elapsed_time, stars)

    pygame.quit()

if __name__ == '__main__':
    main()