import sys

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line: return

        print(line)

main()