import torch.nn as nn

class QNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        self.layer1 = nn.Linear(11, 128)
        self.relu = nn.ReLU()
        self.layer2 = nn.Linear(128, 3)
    
    def forward(self, x):
        x = self.layer1(x)
        
        x = self.relu(x)
        x = self.layer2(x)
        return x
