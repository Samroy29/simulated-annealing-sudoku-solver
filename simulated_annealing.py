import random
import numpy as np
import copy
from math import exp
import matplotlib.pyplot as plt


def random_switch(field):
    fieldc = field.copy()  
    x = random.randint(0, 8)          
    y1, y2 = random.sample(range(9), 2)  
    fieldc[x, y1], fieldc[x, y2] = fieldc[x, y2], fieldc[x, y1]
    return fieldc

def get_fitness(field):
    arr = field
    fitness = 0
    
    for j in range(9):
        if len(set(arr[:, j])) != 9:
            fitness -= 1
    
    for block_row in range(3):
        for block_col in range(3):
            block = arr[block_row*3:block_row*3+3, block_col*3:block_col*3+3].flatten()
            if len(set(block)) != 9:
                fitness -= 1
    return fitness

def prob_function(curr_fit, neighbour_fit, temp):
    delta = neighbour_fit - curr_fit
    return exp(delta / temp)  


sudoku = np.zeros((9, 9), dtype=int)
for i in range(9):
    for y in range(9):
        sudoku[i, y] = y + 1

curr_fit = get_fitness(sudoku)
status_quo = copy.deepcopy(sudoku)


max_iter = 50000  
iteration = 0
temp = 0.999

fitness_evo_y = []
iterations_x = []


while curr_fit != 0 and iteration < max_iter:
    quo_neigh = random_switch(status_quo)
    neighbour_fit = get_fitness(quo_neigh)

    if curr_fit <= neighbour_fit:
        status_quo = quo_neigh
        curr_fit = neighbour_fit
        print("Nachbar übernommen:", curr_fit)
    else:
        rdm = random.uniform(0,1)
        prob = prob_function(curr_fit, neighbour_fit, temp)
        if prob > rdm:
            status_quo = quo_neigh
            curr_fit = neighbour_fit
            print("Schlechter Nachbar akzeptiert | Prob:", prob, "| Fitness:", curr_fit)

    temp *= 0.9998
    iteration += 1
    fitness_evo_y.append(curr_fit)
    iterations_x.append(iteration)

print("Beste Fitness:", curr_fit)
print("Endgültiges Sudoku-Feld:\n", status_quo)

# -----------------------------
# 5. Visualisierung
# -----------------------------
xpoints = np.array(iterations_x)
ypoints = np.array(fitness_evo_y)

plt.figure(figsize=(10,6))
plt.plot(xpoints, ypoints, color='blue')
plt.xlabel("Iteration")
plt.ylabel("Fitness")
plt.title("Konvergenz der Fitness über Iterationen")
plt.grid(True)
plt.show()
