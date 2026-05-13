def bucket_sort(values, expected_max):
    buckets = [0] * (expected_max + 1)
    for v in values:
        buckets[v] += 1
    result = []
    for i in range(len(buckets)):
        result.extend([i] * buckets[i])
    return result


if __name__ == "__main__":
    data = [10, 50, 22, 7, 42, 111, 50, 7]
    print(bucket_sort(data, 150))
