import pygame
import random

# 初始化
pygame.init()

# 窗口设置
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("贪吃蛇游戏")

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# 游戏参数
snake_block = 10
snake_speed = 15

# 字体
font = pygame.font.get_default_font()
font_style = pygame.font.Font(font, 20)
score_font = pygame.font.Font(font, 25)


# 显示分数
def show_score(score):
    text = score_font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (0, 0))


# 绘制蛇
def draw_snake(block, snake_body):
    for pos in snake_body:
        pygame.draw.rect(screen, GREEN, (pos[0], pos[1], block, block))


# 提示文字
def show_msg(text, color):
    msg = font_style.render(text, True, color)
    screen.blit(msg, (WIDTH // 6, HEIGHT // 3))


# 主游戏循环
def game_loop():
    game_over = False
    game_close = False

    # 蛇初始坐标 & 移动增量
    x, y = WIDTH // 2, HEIGHT // 2
    x_change, y_change = 0, 0

    snake_body = []
    snake_len = 1

    # 生成食物（对齐格子）
    def create_food():
        x = round(random.randrange(0, WIDTH - snake_block) / snake_block) * snake_block
        y = round(random.randrange(0, HEIGHT - snake_block) / snake_block) * snake_block
        return x, y

    food_x, food_y = create_food()
    clock = pygame.time.Clock()

    while not game_over:
        # 游戏结束界面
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
                        game_loop()

        # 事件监听
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                # 禁止直接反向移动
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
                # 随时按Q退出
                elif event.key == pygame.K_q:
                    game_over = True

        # 撞墙判定
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_close = True

        # 更新蛇位置
        x += x_change
        y += y_change
        screen.fill(BLACK)

        # 绘制食物
        pygame.draw.rect(screen, RED, (food_x, food_y, snake_block, snake_block))

        # 更新蛇身体
        snake_head = [x, y]
        snake_body.append(snake_head)
        if len(snake_body) > snake_len:
            del snake_body[0]

        # 撞到自己判定
        for seg in snake_body[:-1]:
            if seg == snake_head:
                game_close = True

        # 绘制蛇 + 分数
        draw_snake(snake_block, snake_body)
        show_score(snake_len - 1)
        pygame.display.update()

        # 吃到食物
        if x == food_x and y == food_y:
            food_x, food_y = create_food()
            snake_len += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()


if __name__ == "__main__":
    game_loop()