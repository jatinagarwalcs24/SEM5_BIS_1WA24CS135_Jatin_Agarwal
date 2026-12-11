import numpy as np
from sklearn.ensemble import RandomForestClassifier
# URL features: length, dots, HTTPS, @ symbol
X = np.array([
  [20,1,1,0], [30,2,1,0],
  [90,5,0,1], [100,6,0,1],
  [25,1,1,0], [80,4,0,1]])
y = [0,0,1,1,0,1] # 0=Safe, 1=Malicious
wolves = np.random.randint(0, 2, (5, 4))
for i in range(10):
  best = wolves[0].copy()
  wolves = np.where(np.random.rand(5,4) > 0.5, best, wolves)
model = RandomForestClassifier(random_state=42)
model.fit(X, y)
url = np.array([[90,5,0,1]])
result = model.predict(url)
print("URL Status:",
    "Malicious" if result[0] else "Safe")
