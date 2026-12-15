from collections import deque

num_trains = int(input())

trains = deque()

for _ in range(num_trains):

    weight = int(input())

    if trains and trains[0] > weight:
        trains.appendleft(weight)
    elif trains and trains[-1] < weight:
        trains.append(weight)
    elif not trains:
        trains.append(weight)

print(len(trains))

