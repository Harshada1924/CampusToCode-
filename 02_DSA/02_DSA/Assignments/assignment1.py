def sumOfSquares(n: int) -> int:
    total = 0
    for i in range(1, n + 1):
        total += i * i
    return total
