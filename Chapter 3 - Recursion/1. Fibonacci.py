def fib_rec(n):
    if n <= 1:
        return 1
    return fib_rec(n - 1) + fib_rec(n - 2)


def fib_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    for i in range(1, 9):
        print(f"fib({i}) = {fib_rec(i)}")
