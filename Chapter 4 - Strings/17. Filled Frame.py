def print_box(width, height, fillchar):
    print("+" + "-" * width + "+")
    for _ in range(height):
        print("|" + fillchar * width + "|")
    print("+" + "-" * width + "+")


if __name__ == "__main__":
    print_box(5, 3, "*")
    print()
    print_box(7, 5, "$")
