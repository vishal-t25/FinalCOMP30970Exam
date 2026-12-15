from collections import deque
import sys

def main():

    inp = sys.stdin.read().split()

    num_trains = int(inp[0])

    if num_trains == 0:
        print(0)
        return


    weights = []
    for i in range(1,num_trains+1):
        weights.append(int(inp[i]))

    lis = [1] * num_trains
    lds = [1] * num_trains

    for i in range(n-1, -1, -1):
        for j in range(i-1, -1, -1):
            if weights[i] > weights[j]:
                lis[j] = max(lis[j], lis[i]+ 1)
            if weights[i] < weights[j]:
                lds[j] = max(lds[j], lds[i] + 1)

    ans = 0
    for i in range(n):
        ans = max(ans, lis[i] + lds[i] - 1)

    print(ans)



main()

'''dp = [deque()]


max_w = int(inp[1])

min_w = int(inp[1])



for i in range(1,num_trains+1):
    weight = int(inp[i])

    if weight < max_w and weight > min_w:
        continue

    i = 0
    n = len(dp)
    for i in range(n-1,-1,-1):
        c = dp[i].copy()
        #appended = False

        #print(c)

        if c and c[0] > weight:
            c.appendleft(weight)
            dp.append(c)
            
        elif c and c[-1] < weight:
            c.append(weight)
            dp.append(c)
            
        elif not c:
            c.append(weight)
            dp.append(c)

        max_w = min(max_w, c[-1])
        min_w = max(min_w, c[0])
            

    #print(f"{dp}\n")  

max_len = -1
for d in dp:
    max_len = max(max_len, len(d))

print(max_len)

main()






from collections import deque


def main():
num_trains = int(input())

if num_trains == 0:
    print(0)
    return

dp = [deque()]

for _ in range(num_trains):
    curr_dp = [deque()]

    weight = int(input())

for c in dp:
print(c)
curr_dp.append(c)

if c and c[0] > weight:
    c.appendleft(weight)
    curr_dp.append(c)
elif c and c[-1] < weight:
    c.append(weight)
    curr_dp.append(c)
elif not c:
    c.append(weight)
    curr_dp.append(c)

print(f"{curr_dp}\n")  
dp = curr_dp

max_len = -1
for d in dp:
max_len = max(max_len, len(d))

print(max_len)

'''