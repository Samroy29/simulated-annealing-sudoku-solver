# Simulated Annealing Sudoku Solver

Metaheuristic solver for Sudoku using Simulated Annealing with Metropolis criterion.

### Features
- Random row swaps as neighborhood function  
- Fitness = number of correct columns + blocks (9 = solved)  
- Probabilistic acceptance of worse solutions (exp(Δ / T))  
- Exponential cooling schedule (T *= 0.9998)  
- Visualizes convergence with Matplotlib

### Technologies
Python • NumPy • Matplotlib

**Result:** Finds valid Sudoku solutions in < 50,000 iterations starting from a random valid grid.
