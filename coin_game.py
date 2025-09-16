# may-313
#https://github.com/may-313


import pygame
import random

# Initialize pygame
pygame.init()

# -------------------- Screen Setup --------------------
screen_width = 800
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Coin & Obstacle Game")

# -------------------- Colors --------------------
black = (0, 0, 0)
white = (255, 255, 255)
red = (255, 0, 0)
yellow = (255, 255, 0)
dark_gray = (40, 40, 40)
light_gray = (120, 120, 120)

# -------------------- Player Setup --------------------
player_width = 50
player_height = 50
player_x = screen_width // 2 - player_width // 2
player_y = screen_height - player_height - 10
player_speed = 10

# -------------------- Obstacle Setup --------------------
obstacle_width = 150
obstacle_height = 20
obstacle_x = random.randint(0, screen_width - obstacle_width)
obstacle_y = -obstacle_height
obstacle_speed = 3
obstacle_speed_increase = 0.2

# -------------------- Coin Setup --------------------
coin_radius = 15
coin_x = random.randint(coin_radius, screen_width - coin_radius)
coin_y = -coin_radius
coin_speed = 4
coin_speed_increase = 0.2

# -------------------- Game Control --------------------
clock = pygame.time.Clock()
score = 0

# Fonts
normal_font = pygame.font.Font(None, 40)
game_over_font = pygame.font.Font(None, 80)

# Dark mode background
dark_mode = True

# -------------------- Main Loop Variables --------------------
running = True
game_over = False

# -------------------- Main Game Loop --------------------
while running:
    # --- Event Handling ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # Restart game on Enter key after Game Over
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_RETURN:
                game_over = False
                player_x = screen_width // 2 - player_width // 2
                player_y = screen_height - player_height - 10
                obstacle_x = random.randint(0, screen_width - obstacle_width)
                obstacle_y = -obstacle_height
                obstacle_speed = 3
                coin_x = random.randint(coin_radius, screen_width - coin_radius)
                coin_y = -coin_radius
                coin_speed = 4
                score = 0

    # --- Game Logic ---
    if not game_over:
        # Player movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] and player_x < screen_width - player_width:
            player_x += player_speed

        # Obstacle falling
        obstacle_y += obstacle_speed
        if obstacle_y > screen_height:
            obstacle_x = random.randint(0, screen_width - obstacle_width)
            obstacle_y = -obstacle_height
            obstacle_speed += obstacle_speed_increase

        # Coin falling
        coin_y += coin_speed
        if coin_y > screen_height:
            coin_x = random.randint(coin_radius, screen_width - coin_radius)
            coin_y = -coin_radius
            coin_speed += coin_speed_increase

        # Collision detection with obstacle
        if (player_x < obstacle_x + obstacle_width and 
            player_x + player_width > obstacle_x and
            player_y < obstacle_y + obstacle_height and 
            player_y + player_height > obstacle_y):
            game_over = True

        # Collision detection with coin
        if (player_x < coin_x + coin_radius and 
            player_x + player_width > coin_x - coin_radius and
            player_y < coin_y + coin_radius and 
            player_y + player_height > coin_y - coin_radius):
            score += 10
            coin_x = random.randint(coin_radius, screen_width - coin_radius)
            coin_y = -coin_radius

    # --- Drawing Section ---
    # Background color
    screen.fill(black if dark_mode else white)
    
    if game_over:
        # Show Game Over screen
        game_over_text = game_over_font.render("Game Over", True, light_gray)
        screen.blit(game_over_text, (
            screen_width // 2 - game_over_text.get_width() // 2,
            screen_height // 2 - game_over_text.get_height() // 2
        ))

        restart_text = normal_font.render("Press Enter to Play Again", True, light_gray)
        screen.blit(restart_text, (
            screen_width // 2 - restart_text.get_width() // 2,
            screen_height // 2 - restart_text.get_height() // 2 + 50
        ))

        score_text = normal_font.render(f"Final Score: {score}", True, light_gray)
        screen.blit(score_text, (
            screen_width // 2 - score_text.get_width() // 2,
            screen_height // 2 - score_text.get_height() // 2 + 100
        ))
    else:
        # Draw player
        pygame.draw.rect(screen, light_gray, (player_x, player_y, player_width, player_height))
        # Draw obstacle
        pygame.draw.rect(screen, red, (obstacle_x, obstacle_y, obstacle_width, obstacle_height))
        # Draw coin
        pygame.draw.circle(screen, yellow, (coin_x, coin_y), coin_radius)
        # Show score during gameplay
        score_text = normal_font.render(f"Score: {score}", True, light_gray)
        screen.blit(score_text, (10, 10))

    # Update display
    pygame.display.update()
    clock.tick(60)

# Quit pygame
pygame.quit()