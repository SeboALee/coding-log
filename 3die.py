from random import randint

import matplotlib.pyplot as plt

numbers = {
    3: 0,
    4: 0,
    5: 0,
    6: 0,
    7: 0,
    8: 0,
    9: 0,
    10: 0,
    11: 0,
    12: 0,
    13: 0,
    14: 0,
    15: 0,
    16: 0,
    17: 0,
    18: 0,
}


def ran():
    r1 = randint(1, 6)
    r2 = randint(1, 6)
    r3 = randint(1, 6)
    return r1, r2, r3


def main():
    for i in range(100000):
        r1, r2, r3 = ran()
        result = int(r1) + int(r2) + int(r3)
        numbers[result] += 1
    return numbers


main()
x = list(numbers.keys())
y = list(numbers.values())
plt.bar(x, y)

# Set labels
plt.xlabel("number")
plt.ylabel("times")
plt.title("Number Frequency")

plt.show()
