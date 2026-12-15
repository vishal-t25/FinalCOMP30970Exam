
import string

chars = string.ascii_letters + string.digits

def guess(pwd):
    print(pwd, flush=True)

    response = input().strip()

    if response == "ACCESS GRANTED":
        exit()

    # Extract the time from ACCESS DENIED (41 ms)
    t = int(response.split("(")[1].split()[0])

    return t


# Step 1: Find the password length

length = 0

for i in range(1, 21):
    t = guess("A" * i)

    if t != 5:
        length = i
        break


# Step 2: Discover the password one character at a time

password = ""

for i in range(length):

    best_time = -1
    best_char = ""

    for c in chars:

        # Keep the known prefix and test a new character
        attempt = password + c + "A" * (length - i - 1)

        t = guess(attempt)

        if t > best_time:
            best_time = t
            best_char = c

    password += best_char
