import sys

def main():

    def find_factors_sum(x):
        sum = 0
        for i in range (1, x//2 + 1):
            if (x % i == 0):
                sum += i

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