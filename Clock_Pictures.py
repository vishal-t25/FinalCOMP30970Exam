def main():
    n = int(input())

    times1 = list(map(int, input().split()))

    times1.sort()

    diff = times1[-1]

    times2 = list(map(lambda x: (x - diff) % 3600000 , list(map(int, input().split()))))

    times2.sort()

    print(times1)
    print(times2)

    for i in range(n):
        if times1[i] != times2[i]:
            print("impossible")
            return

    print("possible")

main()