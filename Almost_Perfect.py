import sys
from math import sqrt

def main():

    def find_factors_sum(x):
        sum = 0
        for i in range (1, int(sqrt(x) + 1)):
            j = i
            while (x % j == 0):
                sum += j
                j = j * i

        return sum

    for line in sys.stdin:
        if not line: break
        n = int(line.strip())
        
        #print(n)

        s = find_factors_sum(n)

        if abs(s - n) == 0:
            print(f"{n} perfect")
        elif abs(s - n) <= 2:
            print(f"{n} almost perfect")
        else:
            print(f"{n} not perfect")


main()