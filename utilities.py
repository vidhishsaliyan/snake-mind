import pygame
import random
from collections import deque



def color_cell(screen, pos, color, cell_size=15):
    x, y = pos
    pygame.draw.rect(screen, color, (y*cell_size, x*cell_size, cell_size-1, cell_size-1)) 

def draw_snake(screen, snake, cell_size=15):
    head_x, head_y = snake[0]
    color_cell(screen, (head_x, head_y), (255,0,0), cell_size=cell_size)
    for i in range (1, len(snake)):
        x,y = snake[i]
        color_cell(screen, (x,y), (0,255,0), cell_size=cell_size)
    
def get_food(rows, cols, snake):
    free = [(i,j) for i in range(rows) for j in range(cols) if (i,j) not in snake]
    food = random.choice(free)
    # print(food)
    return food

def isAlive(new_head, snake, row, col):
    x, y = new_head
    if x<0 or y<0 or x>=row or y>=col:
        return False
    for i in range (1, len(snake)):
        if new_head == snake[i]:
            return False
    return True


def flood_fill(head, body, rows, cols):
    if head in body or not ((0 <= head[0] < rows) and (0 <= head[1] < cols)):
        return 0
    seen = {head}
    queue = deque([head])
    while queue:
        r, c = queue.popleft()
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_pos = (r+dr, c+dc)
            if((0 <= new_pos[0] < rows) and (0 <= new_pos[1] < cols)) and new_pos not in body and new_pos not in seen:
                seen.add(new_pos)
                queue.append(new_pos)
    return len(seen)

    