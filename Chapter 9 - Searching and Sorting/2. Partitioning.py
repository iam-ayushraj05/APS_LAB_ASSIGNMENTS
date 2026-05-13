def partition2(text):
    a_count = text.count("A")
    return "A" * a_count + "B" * (len(text) - a_count)


def partition3(text):
    a_count = text.count("A")
    b_count = text.count("B")
    c_count = text.count("C")
    return "A" * a_count + "B" * b_count + "C" * c_count


if __name__ == "__main__":
    print(partition2("ABAABBBAAABBBA"))
    print(partition3("ABACCBBCAACCBBA"))
