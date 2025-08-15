import pygame
import random
import time

# Initialize Pygame
pygame.init()

# Load and set the icon
try:
    icon = pygame.image.load("snake_icon.png")
    pygame.display.set_icon(icon)
except pygame.error as e:
    print("Could not load icon:", e)

# Set up display
WIDTH, HEIGHT = 600, 400
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game by WhistlerYT")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 200)

# Snake settings
snake_pos = [100, 50]
snake_body = [[100, 50], [90, 50], [80, 50]]
snake_direction = 'RIGHT'
change_to = snake_direction
speed = 15

# Food settings
food_pos = [random.randrange(1, (WIDTH//10)) * 10,
            random.randrange(1, (HEIGHT//10)) * 10]
food_spawn = True

# Score
score = 0

# FPS controller
clock = pygame.time.Clock()

def show_score():
    font = pygame.font.SysFont('arial', 20)
    score_surface = font.render(f"Score: {score}", True, WHITE)
    win.blit(score_surface, (10, 10))

def game_over():
    font = pygame.font.SysFont('arial', 40)
    game_over_surface = font.render(f"Game Over! Score: {score}", True, RED)
    win.blit(game_over_surface, (WIDTH//6, HEIGHT//3))
    pygame.display.flip()
    time.sleep(2)
    pygame.quit()
    quit()

# Game loop
while True:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake_direction != 'DOWN':
                change_to = 'UP'
            elif event.key == pygame.K_DOWN and snake_direction != 'UP':
                change_to = 'DOWN'
            elif event.key == pygame.K_LEFT and snake_direction != 'RIGHT':
                change_to = 'LEFT'
            elif event.key == pygame.K_RIGHT and snake_direction != 'LEFT':
                change_to = 'RIGHT'

    # Change direction
    snake_direction = change_to

    # Move snake
    if snake_direction == 'UP':
        snake_pos[1] -= 10
    elif snake_direction == 'DOWN':
        snake_pos[1] += 10
    elif snake_direction == 'LEFT':
        snake_pos[0] -= 10
    elif snake_direction == 'RIGHT':
        snake_pos[0] += 10

    # Snake body growing
    snake_body.insert(0, list(snake_pos))
    if snake_pos == food_pos:
        score += 1
        food_spawn = False
    else:
        snake_body.pop()

    # Spawn new food
    if not food_spawn:
        food_pos = [random.randrange(1, (WIDTH//10)) * 10,
                    random.randrange(1, (HEIGHT//10)) * 10]
    food_spawn = True

    # Background
    win.fill(BLACK)

    # Draw snake
    for pos in snake_body:
        pygame.draw.rect(win, GREEN, pygame.Rect(pos[0], pos[1], 10, 10))

    # Draw food
    pygame.draw.rect(win, BLUE, pygame.Rect(food_pos[0], food_pos[1], 10, 10))

    # Game over conditions
    if (snake_pos[0] < 0 or snake_pos[0] >= WIDTH or
        snake_pos[1] < 0 or snake_pos[1] >= HEIGHT):
        game_over()
    for block in snake_body[1:]:
        if snake_pos == block:
            game_over()

    # Show score
    show_score()

    # Refresh game screen
    pygame.display.update()

    # Frame rate
    clock.tick(speed)
