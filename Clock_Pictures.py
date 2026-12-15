def main():
    n = int(input())

    times1 = list(map(int, input().split()))

    times1.sort()

    diff = times1[-1]

    inp = list(map(int, input().split()))

    times2 = list(map(lambda x: (x - diff) % 360000 , inp))

    times3 = list(map(lambda x: (x - diff) % 180000 , inp))

    #times3 = list(map(lambda x: (x - diff) % 180000, inp))

    times2.sort()
    times3.sort()

    inp.sort()

    #print(times1)
    #print(times2)

    for i in range(n):
        if times1[i] != times2[i] and times1[i] != times3[i] and times1[i]!= inp[i]:
            print("impossible")
            return

    print("possible")

main()