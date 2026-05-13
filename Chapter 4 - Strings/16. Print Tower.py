def print_tower(n):
    width = n * 2 + 1
    for i in range(n, 0, -1):
        left = " " * (i) + "#" * (n - i + 1)
        right = "|" + "#" * (n - i + 1)
        if i == n + 1:
            left = " " * n
            right = "|"
        print(f"{left}{right}")
    print(" " * n + "|")
    for i in range(1, n + 1):
        padding = " " * (n - i)
        hashes = "#" * i
        print(f"{padding}{hashes}|{hashes}")
    print("-" * (n * 2 + 1))


if __name__ == "__main__":
    print_tower(3)
