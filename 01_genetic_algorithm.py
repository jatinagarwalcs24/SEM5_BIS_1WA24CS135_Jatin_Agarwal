import random
ITEMS = [(60, 10), (100, 20), (120, 30)]
CAPACITY = 50
pop = [[random.random() for _ in ITEMS] for _ in range(100)]
def fitness(ind):
  w = sum(f * item[1] for f, item in zip(ind, ITEMS))
  v = sum(f * item[0] for f, item in zip(ind, ITEMS))
  return v if w <= CAPACITY else 0

for g in range(1, 10):
  pop.sort(key=fitness, reverse=True)
  best_v = fitness(pop[0])
  print(f"Gen {g:2d} | Best Fractions: {[round(f, 2) for f in pop[0]]} | Value: {best_v:.1f}")
  if best_v >= 240: break

  pool = pop[:30]
  pop = pop[:5] + [
    [
      random.random() if random.random() < 0.1
      else random.choice([p1_gene, p2_gene])
      for p1_gene, p2_gene in zip(random.choice(pool), random.choice(pool))
    ]
    for _ in range(15)
  ]
