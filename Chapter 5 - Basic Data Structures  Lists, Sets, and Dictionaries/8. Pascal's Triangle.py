def pascal(n):
    result = []
    for i in range(n):
        if i == 0:
            result.append([1])
        elif i == 1:
            result.append([1, 1])
        else:
            prev = result[-1]
            new_line = [1]
            for j in range(len(prev) - 1):
                new_line.append(prev[j] + prev[j + 1])
            new_line.append(1)
            result.append(new_line)
    return result


if __name__ == "__main__":
    for row in pascal(5):
        print(row)
