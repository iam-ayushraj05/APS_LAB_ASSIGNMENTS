def number_as_text(n):
    mapping = {0: "ZERO", 1: "ONE", 2: "TWO", 3: "THREE", 4: "FOUR",
               5: "FIVE", 6: "SIX", 7: "SEVEN", 8: "EIGHT", 9: "NINE"}
    result = ""
    for ch in str(n):
        result += mapping[int(ch)] + " "
    return result.strip()


if __name__ == "__main__":
    print(number_as_text(7))
    print(number_as_text(42))
    print(number_as_text(24680))
