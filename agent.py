#model.py has the class QNetwork that defines the network
#agent.py has the class Agent that implements this network and defines the entire agent with all the methods and attributes required to train the network

import torch
from collections import deque
import torch.nn as nn
import random
from model import QNetwork

class Agent:
    def __init__(self):
        self.model = QNetwork()
        self.target_model = QNetwork()  #target network
        self.target_model.load_state_dict(self.model.state_dict()) #initializing the target network with the same weights
        self.optimizer = torch.optim.Adam(self.model.parameters(), lr = 0.001)
        self.loss_fn = nn.MSELoss()
        self.memory = deque(maxlen=100_000)
        self.gamma = 0.9
        self.epsilon = 1.0
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.9982
        self.training_steps = 0
        self.target_update_frequency = 500

    def choose_action(self, state):
        if random.random() < self.epsilon:
            return random.randrange(3)
        with torch.no_grad():
            state = torch.tensor(state, dtype=torch.float32)
            q_values = self.model(state)
        return torch.argmax(q_values).item()

    def remember(self, state, action, reward, next_state, done):
        self.memory.append((state, action, reward, next_state, done))

    def train(self, batch_size=64):
        if len(self.memory) < batch_size:
            return None

        batch = random.sample(self.memory, batch_size)
        states, actions, rewards, next_states, dones = zip(*batch)

        states = torch.tensor(states, dtype=torch.float32)
        actions = torch.tensor(actions, dtype=torch.int64)
        rewards = torch.tensor(rewards, dtype=torch.float32)
        next_states = torch.tensor(next_states, dtype=torch.float32)
        dones = torch.tensor(dones, dtype=torch.float32)

        all_q = self.model(states)
        q_taken = all_q[torch.arange(len(actions)), actions]

        with torch.no_grad():
            next_q = self.target_model(next_states).max(dim=1).values
            targets = rewards + self.gamma * next_q * (1 - dones)

        loss = self.loss_fn(q_taken, targets)
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()

        self.training_steps += 1
        if self.training_steps % self.target_update_frequency == 0:
            self.target_model.load_state_dict(self.model.state_dict())

        return loss.item()
