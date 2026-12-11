import random

# Fitness function
def f(x):
  return x**2 - 4*x + 4

# Initialize 10 cells with random values
cells = [random.uniform(-10, 10) for _ in range(10)]

# Run iterations
for _ in range(100):
  new_cells = cells.copy()

  for i in range(10):
    neighbors = cells[max(0,i-1):min(10,i+2)]

    best = min(neighbors, key=f)

    new_cells[i] = best

  cells = new_cells

# Find best solution
best = min(cells, key=f)

print("Best x:", round(best, 4))
print("Minimum value:", round(f(best), 4))
