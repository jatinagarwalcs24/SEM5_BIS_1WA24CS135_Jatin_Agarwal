import numpy as np
import math

processing_time = np.array([5, 2, 8, 3, 6, 4])
weight = np.array([3, 5, 2, 4, 1, 3])

n = len(processing_time)

n_nests = 10
Pa = 0.25
max_iter = 100
alpha = 0.1
beta = 1.5

def fitness(position):
  order = np.argsort(position)

  completion_time = 0
  total_cost = 0

  for job in order:
    completion_time += processing_time[job]
    total_cost += weight[job] * completion_time

  return total_cost

def levy_flight(size):
  sigma = (
     math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
     / (math.gamma((1 + beta) / 2) * beta *
       2 ** ((beta - 1) / 2))
  ) ** (1 / beta)

  u = np.random.normal(0, sigma, size)
  v = np.random.normal(0, 1, size)
  step = u / (np.abs(v) ** (1 / beta))
  return step

nests = np.random.rand(n_nests, n)
scores = np.array([fitness(x) for x in nests])

best_index = np.argmin(scores)
best_nest = nests[best_index].copy()
best_score = scores[best_index]

for iteration in range(max_iter):

  for i in range(n_nests):

    new_solution = nests[i] + alpha * levy_flight(n)
    new_solution = np.clip(new_solution, 0, 1)

    new_score = fitness(new_solution)

    j = np.random.randint(n_nests)

    if new_score < scores[j]:
       nests[j] = new_solution
       scores[j] = new_score

  abandon_count = max(1, int(Pa * n_nests))

  worst_indices = np.argsort(scores)[-abandon_count:]

  for j in worst_indices:
    nests[j] = np.random.rand(n)
    scores[j] = fitness(nests[j])

  best_index = np.argmin(scores)

  if scores[best_index] < best_score:
     best_score = scores[best_index]
     best_nest = nests[best_index].copy()
best_order = np.argsort(best_nest)

print("Best Job Scheduling Order:")

for job in best_order:
  print("Job J" + str(job + 1), end=" -> ")

print("\nMinimum Weighted Completion Time:", best_score)
