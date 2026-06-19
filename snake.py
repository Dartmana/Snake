#!/usr/bin/env python3
# snake game - arrow keys to move, R to restart, Q to quit
# requires: pip install pygame

import pygame, random, sys

WIN  = 500
CELL = 20
FPS  = 10

BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED   = (200, 0, 0)
WHITE = (255, 255, 255)
GRAY  = (40, 40, 40)

UP    = (0, -1)
DOWN  = (0,  1)
LEFT  = (-1, 0)
RIGHT = (1,  0)


def random_food(snake):
    cells = WIN // CELL
    while True:
        pos = (random.randint(0, cells-1), random.randint(0, cells-1))
        if pos not in snake:
            return pos


def draw_text(surface, text, size, color, cx, cy):
    font = pygame.font.SysFont("monospace", size, bold=True)
    surf = font.render(text, True, color)
    surface.blit(surf, (cx - surf.get_width()//2, cy - surf.get_height()//2))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIN, WIN))
    pygame.display.set_caption("Snake")
    clock = pygame.time.Clock()

    snake     = [(5, 5), (4, 5), (3, 5)]
    direction = RIGHT
    next_dir  = RIGHT
    food      = random_food(snake)
    score     = 0
    game_over = False

    while True:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if game_over:
                    if event.key == pygame.K_r:
                        main(); return
                    if event.key == pygame.K_q:
                        pygame.quit(); sys.exit()
                else:
                    if event.key == pygame.K_UP    and direction != DOWN:  next_dir = UP
                    if event.key == pygame.K_DOWN  and direction != UP:    next_dir = DOWN
                    if event.key == pygame.K_LEFT  and direction != RIGHT: next_dir = LEFT
                    if event.key == pygame.K_RIGHT and direction != LEFT:  next_dir = RIGHT

        if not game_over:
            direction = next_dir
            head  = (snake[0][0] + direction[0], snake[0][1] + direction[1])
            cells = WIN // CELL

            if head in snake or not (0 <= head[0] < cells) or not (0 <= head[1] < cells):
                game_over = True
            else:
                snake.insert(0, head)
                if head == food:
                    score += 10
                    food = random_food(snake)
                else:
                    snake.pop()

        screen.fill(BLACK)
        for x in range(0, WIN, CELL):
            pygame.draw.line(screen, GRAY, (x, 0), (x, WIN))
        for y in range(0, WIN, CELL):
            pygame.draw.line(screen, GRAY, (0, y), (WIN, y))

        pygame.draw.rect(screen, RED, (food[0]*CELL+2, food[1]*CELL+2, CELL-4, CELL-4))
        for seg in snake:
            pygame.draw.rect(screen, GREEN, (seg[0]*CELL+2, seg[1]*CELL+2, CELL-4, CELL-4))

        draw_text(screen, f"Score: {score}", 18, WHITE, 60, 12)

        if game_over:
            draw_text(screen, "GAME OVER",         32, RED,   WIN//2, WIN//2 - 30)
            draw_text(screen, f"Score: {score}",   20, WHITE, WIN//2, WIN//2 + 10)
            draw_text(screen, "R-restart  Q-quit", 18, WHITE, WIN//2, WIN//2 + 45)

        pygame.display.flip()


if __name__ == "__main__":
    main()
