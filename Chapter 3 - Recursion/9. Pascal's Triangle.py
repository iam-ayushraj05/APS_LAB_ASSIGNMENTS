def print_pascal(n):
    line = [1]
    for _ in range(n):
        print(line)
        new_line = [1]
        for j in range(len(line) - 1):
            new_line.append(line[j] + line[j + 1])
        new_line.append(1)
        line = new_line


if __name__ == "__main__":
    print_pascal(5)
