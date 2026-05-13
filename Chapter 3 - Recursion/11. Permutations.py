def calc_permutations(text):
    if len(text) <= 1:
        return {text}
    results = set()
    for i, ch in enumerate(text):
        rest = text[:i] + text[i+1:]
        for perm in calc_permutations(rest):
            results.add(ch + perm)
    return results


if __name__ == "__main__":
    print(sorted(calc_permutations("ABC")))
    print(sorted(calc_permutations("AAC")))
