def str_to_number(text):
    digit_map = {"0":0,"1":1,"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,"9":9}
    negative = False
    start = 0
    if text[0] == "-":
        negative = True
        start = 1
    elif text[0] == "+":
        start = 1

    result = 0
    for i in range(start, len(text)):
        if text[i] not in digit_map:
            raise ValueError(f"Invalid character: {text[i]}")
        result = result * 10 + digit_map[text[i]]
    return -result if negative else result


if __name__ == "__main__":
    print(str_to_number("+123"))
    print(str_to_number("-123"))
    print(str_to_number("7271"))
