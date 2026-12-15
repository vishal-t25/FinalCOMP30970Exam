def main():
    n = int(input())

    times1 = list(map(int, input().split()))

    times1.sort()

    '''diff = times1[-1]

    inp = list(map(int, input().split()))

    times2 = list(map(lambda x: (x - diff) % 360000 , inp))

    times3 = list(map(lambda x: (x - diff) % 180000 , inp))

    #times3 = list(map(lambda x: (x - diff) % 180000, inp))'''

    times2 = list(map(int, input().split()))
    times2.sort()

    rotations = set()

    for i in range(n):
        r = (times2[i] - times1[0] % 360000)

        rotations.add(r)

    possible = True

    #print(times1)
    for r in rotations:
        possible = True
        rotated_times = list(map(lambda x: (x - r) % 360000 , times2))

        rotated_times.sort()

        for i in range(n):
            if times1[i] != rotated_times[i]:
                possible = False
                continue


        if possible:
            print("possible")
            return

    print("impossible")
    

    #print(times1)
    #print(times2)



    '''
    for i in range(n):
        if times1[i] != times2[i] and times1[i] != times3[i] and times1[i]!= inp[i]:
            print("impossible")
            return

    print("possible")
    '''

main()