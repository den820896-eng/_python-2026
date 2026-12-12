import math


def expression(x):
    y = math.exp(-x) * math.cos(x)
    return y


def fibonacci(count=8):
    numbers = []
    a, b = 1, 1
    for _ in range(count):
        numbers.append(a)
        a, b = b, a + b
    return numbers, sum(numbers)
