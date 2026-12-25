# Practical 22: Weather prediction with Naive Bayes
# (temperature, humidity, weather)
data = [
    ("hot", "low", "sunny"), ("hot", "low", "sunny"), ("mild", "low", "sunny"),
    ("hot", "high", "sunny"), ("mild", "high", "rainy"), ("cool", "high", "rainy"),
    ("cool", "high", "rainy"), ("mild", "high", "rainy"), ("cool", "low", "sunny"),
]

def predict(temp, hum):
    scores = {}
    for w in ["sunny", "rainy"]:
        rows = [r for r in data if r[2] == w]
        p_w = len(rows) / len(data)
        p_t = (sum(r[0] == temp for r in rows) + 1) / (len(rows) + 3)  # Laplace smoothing
        p_h = (sum(r[1] == hum for r in rows) + 1) / (len(rows) + 2)
        scores[w] = p_w * p_t * p_h
    total = sum(scores.values())
    return {w: s / total for w, s in scores.items()}

for t, h in [("hot", "low"), ("cool", "high")]:
    result = predict(t, h)
    print(t, h, "->", max(result, key=result.get), {w: round(p, 3) for w, p in result.items()})
