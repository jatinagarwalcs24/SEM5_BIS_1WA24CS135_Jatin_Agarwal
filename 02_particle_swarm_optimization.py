import random, math

cities = [(0,0), (2,3), (5,2), (6,6), (1,5)]

def distance(route):
  d=0
  for i in range(5):
    d += math.dist(cities[route[i]], cities[route[(i+1)%5]])
  return d

particles = [random.sample(range(5), 5) for _ in range(5)]
best = min(particles, key=distance)
for _ in range(50):
  for p in particles:
     new = p.copy()
     a, b = random.sample(range(5), 2)
     new[a], new[b] = new[b], new[a]

     if distance(new) < distance(p):
        p[:] = new

     if distance(p) < distance(best):
        best = p.copy()

print("Best Route:", best)
print("Shortest Distance:", round(distance(best), 2))
