def from_roman_number(roman_number):
    value_map = {"I": 1, "V": 5, "X": 10, "L": 50,
                 "C": 100, "D": 500, "M": 1000}
    value = 0
    last = 0
    for ch in reversed(roman_number):
        current = value_map[ch]
        if current >= last:
            value += current
            last = current
        else:
            value -= current
    return value


def to_roman_number(value):
    mapping = [(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),
               (90,"XC"),(50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
    result = ""
    for factor, numeral in mapping:
        while value >= factor:
            result += numeral
            value -= factor
    return result


if __name__ == "__main__":
    print(from_roman_number("MCMLXXI"))
    print(to_roman_number(444))
