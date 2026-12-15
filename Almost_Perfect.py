import sys
from math import sqrt

def main():

    def sieve(n):
        marked = [False] * (n + 1)
        primes = []
        for i in range(2, n + 1):
            if marked[i]:
                continue
            primes.append(i)
            step = i
            for j in range(i * i, n + 1, step):
                marked[j] = True
        return primes

    def find_factors_sum(x):
        sum = 1
        factors = set()
        for i in range (2, int(sqrt(x) + 1)):
            j = i
            while (x % j == 0):
                if j in factors:
                    continue
                elif x//j in factors:
                    sum += j
                else:
                    sum += j + (x//j)
                j = j * i

        return sum

    for line in sys.stdin:
        if not line: break
        n = int(line.strip())
        
        #print(n)

        s = find_factors_sum(n)


        primes = sieve(int(sqrt(n))+1)

        sum = 1
        for p in primes:
            x = p
            num = n
            if num % x == 0:
                sum += x
                x = p*x

        s = sum
                



        print(sum)


        if abs(s - n) == 0:
            print(f"{n} perfect")
        elif abs(s - n) <= 2:
            print(f"{n} almost perfect")
        else:
            print(f"{n} not perfect")


main()