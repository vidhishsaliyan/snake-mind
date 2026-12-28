import torch
from snake_game_for_agent import SnakeEnv, DISPLAY_X, DISPLAY_Y, ROWS, COLS, CELL_SIZE
from utilities import draw_snake, color_cell
from agent import Agent
import pygame

agent = Agent()
agent.epsilon = 0.0 #so that all choose_action comes from the network and not random
agent.model.load_state_dict(torch.load('snake_model_v5_target_network_2.pth', weights_only=True))
game = SnakeEnv()
pygame.init()
screen = pygame.display.set_mode((DISPLAY_X, DISPLAY_Y))
clock = pygame.time.Clock()
font = pygame.font.Font(None, 30)
done = False
running = True
score = 0
FPS = 45
game.reset()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and done:
            print('restart pressed')
            done = False
            game.reset()

    if not done:
        screen.fill((20,20,20))
        draw_snake(screen, game.get_snake(), cell_size=CELL_SIZE)
        color_cell(screen, game.get_food_coordinates(), (255,255,255), cell_size=CELL_SIZE)
        state = game.get_state()
        action = agent.choose_action(state)
        reward, done = game.step(action)
    else:
        text = f"score: {game.score}   press r to restart"
        screen.blit(font.render(text, True, (100,0,0)), (10,10))

    pygame.display.flip()

    clock.tick(FPS)

