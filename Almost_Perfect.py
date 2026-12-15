import sys

def main():
    for line in sys.stdin:
        if not line: break
        n = int(line.strip())
        
        print(n)

main()