import pygame
import random

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("贪吃蛇游戏")

# 颜色
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

snake_block = 10
snake_speed = 15
big_food = 16
normal_food = 10

# 字体
font = pygame.font.get_default_font()
font_style = pygame.font.Font(font, 20)
score_font = pygame.font.Font(font, 25)

def show_score(score):
    text = score_font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (0, 0))

def draw_snake(block, snake_body):
    for pos in snake_body:
        pygame.draw.rect(screen, GREEN, (pos[0], pos[1], block, block))

def show_msg(text, color):
    msg = font_style.render(text, True, color)
    screen.blit(msg, (WIDTH // 6, HEIGHT // 3))

def game_loop():
    game_over = False
    game_close = False

    x, y = WIDTH // 2, HEIGHT // 2
    x_change, y_change = 0, 0

    snake_body = []
    snake_len = 1
    food_size = big_food

    def create_food(size):
        x = round(random.randrange(0, WIDTH - size) / snake_block) * snake_block
        y = round(random.randrange(0, HEIGHT - size) / snake_block) * snake_block
        return x, y

    food_x, food_y = create_food(food_size)
    clock = pygame.time.Clock()

    while not game_over:
        while game_close:
            screen.fill(BLACK)
            show_msg("Game Over! Q=Quit  C=Restart", RED)
            show_score(snake_len - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_close = False
                        x, y = WIDTH // 2, HEIGHT // 2
                        x_change, y_change = 0, 0
                        snake_body = []
                        snake_len = 1
                        food_size = big_food
                        food_x, food_y = create_food(food_size)

        # 事件监听
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    game_over = True
                if event.key == pygame.K_LEFT and x_change != snake_block:
                    x_change = -snake_block
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change != -snake_block:
                    x_change = snake_block
                    y_change = 0
                elif event.key == pygame.K_UP and y_change != snake_block:
                    y_change = -snake_block
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change != -snake_block:
                    y_change = snake_block
                    x_change = 0

        # 撞墙
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_close = True

        x += x_change
        y += y_change
        screen.fill(BLACK)

        # 绘制食物
        pygame.draw.rect(screen, RED, (food_x, food_y, food_size, food_size))

        snake_head = [x, y]
        snake_body.append(snake_head)
        if len(snake_body) > snake_len:
            del snake_body[0]

        # 撞自己
        for seg in snake_body[:-1]:
            if seg == snake_head:
                game_close = True

        draw_snake(snake_block, snake_body)
        current_score = snake_len - 1
        show_score(current_score)

        # 5分后缩小食物
        if current_score >= 5 and food_size == big_food:
            food_size = normal_food
            food_x, food_y = create_food(food_size)

        pygame.display.update()

        # ========== 修复：矩形碰撞检测 ==========
        snake_rect = pygame.Rect(x, y, snake_block, snake_block)
        food_rect = pygame.Rect(food_x, food_y, food_size, food_size)
        if snake_rect.colliderect(food_rect):
            food_x, food_y = create_food(food_size)
            snake_len += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()

if __name__ == "__main__":
    game_loop()