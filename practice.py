import numpy as np
import torch 
a = np.array(
    [[1,2,3],
     [4,5,6],
     [7,8,9]])

b = torch.tensor(
    [[1,2,3],
     [4,5,6],
     [7,8,9]])
rows = [0,1,2]
cols = [2,1,0]

print(a[rows, cols])
print(b[rows, cols])
print(list(range(10)))