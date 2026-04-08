import pygame
import random
import sys

# 1. SETUP
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ConnEQt Dodge Game")
clock = pygame.time.Clock()

# 2. ACTORS
player = pygame.Rect(400, 500, 50, 50)
enemy = pygame.Rect(random.randint(0, 750), 0, 50, 50)
speed = 8
score = 0

# 3. GAME LOOP
running = True
game_over = False

while running:
    screen.fill((30, 30, 30)) # Dark background

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        # Movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player.x > 0:
            player.x -= 10
        if keys[pygame.K_RIGHT] and player.x < WIDTH - 50:
            player.x += 10

        # Gravity
        enemy.y += speed
        if enemy.y > HEIGHT:
            enemy.y = -50
            enemy_x = random.randint(0, 750)
            enemy.x = enemy_x
            score += 1
            speed += 0.5 # Difficulty curve

        # Collision
        if player.colliderect(enemy):
            game_over = True

        # Draw Game
        pygame.draw.rect(screen, (0, 255, 255), player)
        pygame.draw.rect(screen, (255, 50, 50), enemy)
    
    else:
        # GAME OVER SCREEN (Prevents freezing)
        font = pygame.font.SysFont("Arial", 50)
        text = font.render(f"GAME OVER! Score: {score}", True, (255, 255, 255))
        exit_text = font.render("Press ESC to Close", True, (200, 200, 200))
        screen.blit(text, (WIDTH//2 - 200, HEIGHT//2 - 50))
        screen.blit(exit_text, (WIDTH//2 - 180, HEIGHT//2 + 50))
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            running = False

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
