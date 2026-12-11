import random

cities = [0, 1, 2, 3]
distance = [
   [0, 10, 15, 20],
   [10, 0, 35, 25],
   [15, 35, 0, 30],
   [20, 25, 30, 0]]

def fitness(route):
  total = 0
  for i in range(len(route) - 1):
     total += distance[route[i]][route[i+1]]
  return total

best = None
best_distance = 9999

for _ in range(100):
  route = random.sample(cities, len(cities))
  d = fitness(route)

  if d < best_distance:
     best = route
     best_distance = d

print("Best Route:", best)
print("Distance:", best_distance)
