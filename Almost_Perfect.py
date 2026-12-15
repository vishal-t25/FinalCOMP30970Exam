import sys
from math import prod

from itertools import combinations,permutations, product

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

    '''def find_factors_sum(x):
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

        return sum'''

    '''Too inefficient again'''


    def find_prime_factors(primes, number):

        factors = []

        for prime in primes:
            while number % prime == 0:
                factors.append(prime)
                number //= prime

    
            

        return factors




    for line in sys.stdin:
        if not line: break
        n = int(line.strip())
        
        #print(n)

        s = 0


        primes = sieve(n)

        tsum = 1

        factors = find_prime_factors(primes, n)


        #print(factors)

        i = len(factors) - 1

        while i > 0:

            combs = list(set((combinations(factors,i))))

            for c in combs:
                #print(prod(c))
                tsum += prod(c)

            i -= 1


        #print(tsum)

        if abs(tsum - n) == 0:
            print(f"{n} perfect")
        elif abs(tsum - n) <= 2:
            print(f"{n} almost perfect")
        else:
            print(f"{n} not perfect")


main()