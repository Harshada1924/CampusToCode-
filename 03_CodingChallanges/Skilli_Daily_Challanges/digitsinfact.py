import math

def digitsInFactorial(n: int) -> int:

    if n <= 1:
        return 1

    count = 0

    for i in range(1, n + 1):
        count = count + math.log10(i)

    return int(count) + 1