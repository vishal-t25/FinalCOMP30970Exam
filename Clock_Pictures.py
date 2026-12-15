n = int(input())

times1 = list(map(int, input().split()))

times1.sort()

diff = times1[0]

times2 = list(map(lambda x: (x - diff) % 3600000 , list(map(int, input().split()))))

times2.sort()

print(times2)