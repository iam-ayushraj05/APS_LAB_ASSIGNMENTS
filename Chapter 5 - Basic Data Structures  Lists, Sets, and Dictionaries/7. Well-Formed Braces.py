def check_parentheses(braces_input):
    matching = {")": "(", "]": "[", "}": "{"}
    opening = set("([{")
    closing = set(")]}")
    stack = []
    for ch in braces_input:
        if ch in opening:
            stack.append(ch)
        elif ch in closing:
            if not stack or stack[-1] != matching[ch]:
                return False
            stack.pop()
        else:
            return False
    return len(stack) == 0


if __name__ == "__main__":
    print(check_parentheses("(())"))
    print(check_parentheses("({[]})"))
    print(check_parentheses("((])"))
