import pygame
import sys

# Initialize pygame
pygame.init()

# Create window
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("My First Pygame Window")

# Colors
BLACK = (0, 0, 0)
RED = (200, 0, 0)

# Ball setup
x, y = 300, 200
speed_x, speed_y = 3, 3
radius = 50

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move ball
    x += speed_x
    y += speed_y

    # Bounce from edges
    if x - radius <= 0 or x + radius >= 600:
        speed_x *= -1
    if y - radius <= 0 or y + radius >= 400:
        speed_y *= -1

    # Draw everything
    screen.fill(BLACK)
    pygame.draw.circle(screen, RED, (x, y), radius)
    pygame.display.flip()
    pygame.time.delay(10)
