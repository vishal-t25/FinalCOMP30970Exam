
n, m = map(int, input().split())
stops = list(map(int, input().split()))
waits = list(map(int, input().split()))

def possible(v):
    time = 0.0
    prev = 0

    for x, w in zip(stops, waits):
        time += (x - prev) / v
        time = max(time, x)
        time += w
        prev = x

    time += (m - prev) / v

    return time <= m

low = 0.0
high = 1e9

if not possible(high):
    print("IMPOSSIBLE")
else:
    for _ in range(100):
        mid = (low + high) / 2

        if possible(mid):
            high = mid
        else:
            low = mid

    print(f"{high:.12f}")
