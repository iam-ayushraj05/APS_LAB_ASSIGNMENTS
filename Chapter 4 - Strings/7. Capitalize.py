def capitalize(text):
    result = ""
    capitalize_next = True
    for ch in text:
        if ch == " ":
            capitalize_next = True
            result += ch
        elif capitalize_next:
            result += ch.upper()
            capitalize_next = False
        else:
            result += ch
    return result


def capitalize_special(words, ignorable_words):
    result = []
    for i, word in enumerate(words):
        if i == 0 or word not in ignorable_words:
            result.append(word[0].upper() + word[1:] if word else word)
        else:
            result.append(word)
    return result


if __name__ == "__main__":
    print(capitalize("this is a very special title"))
    print(capitalize_special(["this", "is", "a", "title"], ["is", "a"]))
