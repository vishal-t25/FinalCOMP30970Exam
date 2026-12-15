from collections import deque

num_trains = int(input())

#trains = deque()

dp = [deque()]

for _ in range(num_trains):
    curr_dp = dp

    weight = int(input())

    for c in curr_dp:
        curr_dp.append(c)

        if c and c[0] > weight:
            c.appendleft(weight)
        elif c and c[-1] < weight:
            c.append(weight)
        elif not c:
            c.append(weight)

    dp = curr_dp

max_len = -1
for d in dp:
    max_len = max(max_len, len(d))

print(max_len)

