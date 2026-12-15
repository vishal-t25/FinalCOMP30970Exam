import heapq

n = int(input())

order = []
counts = [0] * (n+2)

for _ in range(n):
    v = int(input())
    order.append(v)
    counts[v] += 1

root = order[-1]

degree = [0] * (n+2)

for i in range(1,n+2):
    if i == root:
        degree[i] = counts[i]
    else:
        degree[i] = counts[i] + 1

leaves = []

for i in range(1, n+2):
    if degree[i] == 1:
        heapq.heappush(leaves, i)

output = []
valid = True

for idx, v, in enumerate(order):

    if not leaves:
        valid = False
        break

    u = heapq.heappop(leaves)

    if u == root:
        valid = False
        break

    if degree[v] == 0 or u == v:
        valid = False
        break

    if idx < n-1 and degree[v] == 1:
        valid = False
        break

    output.append(u)

    degree[u] = 0
    degree[v] -= 1

    if degree[v] == 1:
        heapq.heappush(leaves,v)

if not valid:
    print("Error")
else:
    print(*output,sep = "\n")