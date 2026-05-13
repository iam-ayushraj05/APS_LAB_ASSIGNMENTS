def check_braces(text):
    count = 0
    for ch in text:
        if ch == "(":
            count += 1
        elif ch == ")":
            count -= 1
        if count < 0:
            return False
    return count == 0


if __name__ == "__main__":
    print(check_braces("(())"))
    print(check_braces("()()"))
    print(check_braces("(()))"))
    print(check_braces("((()"))
