import pygame

from utilities import color_cell, draw_snake, get_food, isAlive

pygame.init()

DISPLAY_X, DISPLAY_Y = 600, 450
CELL_SIZE = 15
COLS = DISPLAY_X//CELL_SIZE
ROWS = DISPLAY_Y//CELL_SIZE

screen = pygame.display.set_mode((DISPLAY_X, DISPLAY_Y))
clock = pygame.time.Clock()
font = pygame.font.Font(None, 30)

initial_snake = [(0,0), (-1,0)]
snake = initial_snake.copy()

food = get_food(ROWS, COLS, snake)

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
KEYS = {
    pygame.K_UP: UP, pygame.K_DOWN: DOWN,
    pygame.K_LEFT: LEFT, pygame.K_RIGHT: RIGHT
}

direction = RIGHT
temp_direction = direction

running = True
alive = True
score = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key in KEYS:
            temp_direction = KEYS[event.key]
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and not alive:
            print('restart pressed')
            alive = True
            score = 0
            snake = initial_snake.copy()
            direction = temp_direction = RIGHT
    
    if (-temp_direction[0], -temp_direction[1]) != direction:
        direction = temp_direction
    if alive:
        new_head = (snake[0][0]+direction[0], snake[0][1]+direction[1])
        snake.insert(0, new_head)
        alive = isAlive(new_head, snake, ROWS, COLS)
        if(new_head == food):
            score += 10
            print(score)
            food = get_food(ROWS, COLS, snake)
        else:
            snake.pop()

    screen.fill((20,20,20))
    if alive:
        draw_snake(screen, snake, cell_size=CELL_SIZE)
        color_cell(screen, food, (255,255,255), cell_size=CELL_SIZE)
    else:
        text = f"score: {score}   press r to restart"
        screen.fill((150,0,0))
        screen.blit(font.render(text, True, (0,0,0)), (10,10))
    pygame.display.flip()

    clock.tick(15)

pygame.quit()