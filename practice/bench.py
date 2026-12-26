import random, time
from slow import unique_sorted
random.seed(1)
data = [random.randint(0, 1500) for _ in range(6000)]
start = time.perf_counter()
result = unique_sorted(data)
seconds = time.perf_counter() - start
assert result == sorted(set(data)), "wrong result"
print(f"score_ms: {seconds * 1000:.2f}")
