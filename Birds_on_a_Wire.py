def main():
    length_wire, distance_between, num_birds = map(int, input().split())

    if num_birds == 0:
        if length_wire < 12:
            print(0)
            return

        count = ((length_wire - 12) // distance_between)+1
        print(count)
        return
    
    birds = []
    for _ in range(num_birds):
        birds.append(int(input()))

    birds.sort()

    count = 0

    left = birds[0] - 6

    right = (length_wire - 6) - birds[-1]

    count += (left//distance_between) + (right//distance_between)

    i = 0

    while i < num_birds - 1:
        j = i+1

        curr_dist = birds[j] - birds[i]

        #print(birds[j] - birds[i])
        #print(curr_dist// distance_between)

        count += max((curr_dist// distance_between) - 1, 0)

        i += 1





    print(count)


main()