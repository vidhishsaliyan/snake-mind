import torch
from snake_game_for_agent import SnakeEnv, DISPLAY_X, DISPLAY_Y, ROWS, COLS, CELL_SIZE
from agent import Agent

agent = Agent()
agent.epsilon = 0.0 #so that all choose_action comes from the network and not random
agent.model.load_state_dict(torch.load('snake_model_v5_3.pth', weights_only=True))
game = SnakeEnv()
score = 0
episodes = 100
scores = []


for episode in range(episodes):
    game.reset()
    done = False
    while not done:
        state = game.get_state()
        action = agent.choose_action(state)
        reward, done = game.step(action)
    print(f"episode: {episode+1}  score: {game.score}")
    scores.append(game.score)

print(scores)
print(f"games played: {len(scores)}  avg_score: {sum(scores)/len(scores)}  best_score: {max(scores)}  worst_score: {min(scores)}")
