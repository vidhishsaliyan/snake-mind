from turtle import heading

from utilities import isAlive, get_food, draw_snake, color_cell, flood_fill
import pygame

DISPLAY_X, DISPLAY_Y = 600, 450
CELL_SIZE = 15
COLS = DISPLAY_X//CELL_SIZE #40
ROWS = DISPLAY_Y//CELL_SIZE #30

pygame.init()
screen = pygame.display.set_mode((DISPLAY_X, DISPLAY_Y))
clock = pygame.time.Clock()


UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
CLOCKWISE = [UP, RIGHT, DOWN, LEFT]

class SnakeEnv:
    def reset(self):
        self.snake = [(15, 10), (15, 9), (15, 8)]
        self.direction = RIGHT
        self.food = get_food(ROWS, COLS, self.snake)
        self.score = 0
        self.hunger = 0 


    def step(self, action):
        i = CLOCKWISE.index(self.direction)
        turn = [0,1,-1][action]
        self.direction = CLOCKWISE[(i+turn)%4]
        head_x, head_y = self.snake[0]
        new_head = (head_x + self.direction[0], head_y + self.direction[1])
        eating = new_head == self.food

        self.snake.insert(0, new_head)

        if eating:
            self.score += 1
            self.hunger = 0
            self.food = get_food(ROWS, COLS, self.snake)
            return 10, False
        else:
            self.hunger += 1
            self.snake.pop()

        if not isAlive(new_head, self.snake, ROWS, COLS) or self.hunger > 100*len(self.snake):
            return -10, True #reward, done

        return 0, False


    def get_state(self):

        i = CLOCKWISE.index(self.direction)
        danger = []
        head = self.snake[0]
        for turn in [0,1,-1]:
            count = 0
            dr, dc = CLOCKWISE[(i+turn)%4]
            temp_head = (head[0]+dr, head[1]+dc)
            while (0<=temp_head[0]<ROWS and 0<=temp_head[1]<COLS) and temp_head not in self.snake[:-1]:
                count+=1
                temp_head = (temp_head[0]+dr, temp_head[1]+dc)
            danger_one_direction = 1/(count+1)

            # danger.append(not isAlive(temp_head, [temp_head]+self.snake[:-1], ROWS, COLS))
            # reachable = flood_fill(temp_head, self.snake[:-1], ROWS, COLS)
            # danger_one_direction = reachable/(ROWS*COLS - len(self.snake) + 1)
            danger.append(danger_one_direction)

        heading = [self.direction == d for d in [UP, DOWN, LEFT, RIGHT]]

        food_direction = [
            head[0]>self.food[0], head[0]<self.food[0],
            head[1]>self.food[1], head[1]<self.food[1]
        ]

        return [int(v) for v in danger+heading+food_direction]

    def get_snake(self):
        return self.snake
    def get_food_coordinates(self):
        return self.food
    

#CODE TO RUN THE GAME WITH ALL RANDOM MOVES (FOR GAME TESTING)

# import random

# env = SnakeEnv()
# env.reset()
# steps = 0
# done = False
# running = True

# while running and not done:
#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False

#     reward, done = env.step(random.randrange(3))
#     steps += 1    
#     if not done:
#         print(env.get_state())
#     screen.fill((20,20,20))
#     draw_snake(screen, env.get_snake(), cell_size=CELL_SIZE)
#     color_cell(screen, env.get_food_coordinates(), (255,255,255), cell_size=CELL_SIZE)
#     pygame.display.flip()

#     clock.tick(30)

pygame.quit()
# print("Steps:", steps, "Score:", env.score)