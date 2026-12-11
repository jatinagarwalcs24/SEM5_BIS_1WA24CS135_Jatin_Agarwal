import random
d = [[0, 2, 3],
   [2, 0, 4],
   [3, 4, 0]]
n = len(d)
p = [[1]*n for _ in range(n)]
best, cost = None, float('inf')
for _ in range(20):
  path = [random.randrange(n)]
  while len(path) < n:
      c = [i for i in range(n) if i not in path]
      path.append(max(c, key=lambda x: p[path[-1]][x]/d[path[-1]][x]))
  total = sum(d[path[i]][path[(i+1)%n]] for i in range(n))
  if total < cost:
      best, cost = path[:], total
  for i in range(n):
      a, b = path[i], path[(i+1)%n]
      p[a][b] += 1/total
print("Path:", best + [best[0]])
print("Cost:", cost)
