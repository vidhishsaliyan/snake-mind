import torch
from agent import Agent
from snake_game_for_agent import SnakeEnv
import math

EPISODES = 3000
game = SnakeEnv()
agent = Agent()
scores = []
best = 0
recent_worst = math.inf
recent_losses = []
log_file = open('training_log.txt', 'w')

try:
    for episode in range (1, EPISODES+1):
        game.reset()
        state = game.get_state()
        done = False
        while not done:
            action = agent.choose_action(state)
            reward, done = game.step(action)
            next_state = game.get_state()
            agent.remember(state, action, reward, next_state, done)
            loss = agent.train(batch_size=64)
            if loss is not None:
                recent_losses.append(loss)
            state = next_state


        agent.epsilon = max(agent.epsilon_min, agent.epsilon*agent.epsilon_decay)
        scores.append(game.score)
        best = max(best, game.score)
        recent_worst = min(recent_worst, game.score)
        line = f"game: {episode}  socre: {game.score}  recent_worst(50 games): {recent_worst}  best: {best}"
        print(line, file=log_file, flush=True)

        if episode%50 == 0:
            recent_scores = scores[-50:]
            avg_recent_score = sum(recent_scores)/len(recent_scores)
            avg_recent_loss = sum(recent_losses)/len(recent_losses) if recent_losses else "N/A"
            print(f'game: {episode}  average_recent_score: {avg_recent_score:.2f}  best: {best}  recent_worst: {recent_worst}  epsilon: {agent.epsilon:.2f}  average_recent_loss: {avg_recent_loss:.2f}')
            recent_losses = []
            recent_worst = math.inf

except KeyboardInterrupt:
    print(f"Training stopped early during game {episode}")
    log_file.close()

torch.save(agent.model.state_dict(), "snake_model_v5_target_network_2.pth")
log_file.close()



