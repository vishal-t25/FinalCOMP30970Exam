

min_n, max_n, bases = map(int, input().split())

def is_pal(x, base):
    digits = []

    while x // base > 0:
        digits.append(x %base)
        x = x // base

    return digits == digits[::-1]

def gen(out, base):
    val = int(base, 2)
    if is_pal(val,2):
        out.add(val)
    if len(base) < 20:
        gen(out, '0' + base + '0')
        gen(out, '1' + base + '1')

pals = set()

gen(pals, "0")
gen(pals, "1")
gen(pals, "00")
gen(pals, "11")

cur = pals

for base in range(3, bases+1):
    cur = {x for x in cur if is_pal(x,base)}

print(sum(min_n<=x<= max_n for x in cur))



