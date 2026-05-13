def find_longest_growing_sequence(values):
    if not values:
        return []
    longest = []
    current = [values[0]]
    for i in range(1, len(values)):
        if values[i] >= values[i - 1]:
            current.append(values[i])
        else:
            if len(current) > len(longest):
                longest = current
            current = [values[i]]
    if len(current) > len(longest):
        longest = current
    return longest


if __name__ == "__main__":
    print(find_longest_growing_sequence([7, 2, 7, 1, 2, 5, 7, 1]))
