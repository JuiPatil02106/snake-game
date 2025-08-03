import pygame
import time
import random
import os

pygame.init()

# Screen setup
width, height = 600, 400
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("🐍 Snake Game")

# Global vars
snake_block = 10
clock = pygame.time.Clock()

# Fonts
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 20)

# Difficulty settings
difficulty_speeds = {
    'E': 10,
    'M': 15,
    'H': 20
}
color_themes = {
    'E': {"bg": (230, 255, 250), "snake": (0, 128, 0), "food": (255, 0, 0)},
    'M': {"bg": (240, 240, 240), "snake": (255, 165, 0), "food": (255, 20, 147)},
    'H': {"bg": (30, 30, 30), "snake": (173, 216, 230), "food": (255, 215, 0)}
}

# Functions
def show_score(score, high_score):
    value = score_font.render(f"Score: {score}   High Score: {high_score}", True, (0, 0, 0))
    win.blit(value, [10, 10])

def draw_snake(snake_block, snake_list, color):
    for x in snake_list:
        pygame.draw.rect(win, color, [x[0], x[1], snake_block, snake_block])

def message(msg, color, y_offset=0):
    mesg = font_style.render(msg, True, color)
    win.blit(mesg, [width / 6, height / 3 + y_offset])

def get_high_score():
    if not os.path.exists("highscore.txt"):
        with open("highscore.txt", "w") as f:
            f.write("0")
    with open("highscore.txt", "r") as f:
        return int(f.read())

def save_high_score(score):
    high = get_high_score()
    if score > high:
        with open("highscore.txt", "w") as f:
            f.write(str(score))

def select_difficulty():
    selecting = True
    while selecting:
        win.fill((255, 255, 255))
        message("Choose Difficulty:", (0, 0, 0), y_offset=-20)
        message("E - Easy | M - Medium | H - Hard", (0, 0, 0), y_offset=20)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_e:
                    return 'E'
                elif event.key == pygame.K_m:
                    return 'M'
                elif event.key == pygame.K_h:
                    return 'H'
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()


def game_loop():
    difficulty = select_difficulty()
    speed = difficulty_speeds[difficulty]
    theme = color_themes[difficulty]
    bg_color = theme["bg"]
    snake_color = theme["snake"]
    food_color = theme["food"]

    game_over = False
    game_close = False

    x = width / 2
    y = height / 2

    x_change = 0
    y_change = 0

    snake_list = []
    length = 1

    foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
    foody = round(random.randrange(0, height - snake_block) / 10.0) * 10.0

    high_score = get_high_score()

    while not game_over:

        while game_close:
            win.fill(bg_color)
            message("Game Over! Press R-Play or Q-Quit", (255, 0, 0))
            show_score(length - 1, high_score)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_r:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    x_change = -snake_block
                    y_change = 0
                elif event.key == pygame.K_RIGHT:
                    x_change = snake_block
                    y_change = 0
                elif event.key == pygame.K_UP:
                    y_change = -snake_block
                    x_change = 0
                elif event.key == pygame.K_DOWN:
                    y_change = snake_block
                    x_change = 0

        if x >= width or x < 0 or y >= height or y < 0:
            game_close = True

        x += x_change
        y += y_change
        win.fill(bg_color)
        pygame.draw.rect(win, food_color, [foodx, foody, snake_block, snake_block])
        snake_head = [x, y]
        snake_list.append(snake_head)
        if len(snake_list) > length:
            del snake_list[0]

        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        draw_snake(snake_block, snake_list, snake_color)
        show_score(length - 1, high_score)
        pygame.display.update()

        if x == foodx and y == foody:
            foodx = round(random.randrange(0, width - snake_block) / 10.0) * 10.0
            foody = round(random.randrange(0, height - snake_block) / 10.0) * 10.0
            length += 1
            speed += 0.2

        clock.tick(speed)

    save_high_score(length - 1)
    pygame.quit()
    quit()

game_loop()
