def all_palindrome_parts_rec(text):
    results = set()

    def find_palindromes(s):
        if len(s) < 2:
            return
        for i in range(len(s)):
            for j in range(i + 2, len(s) + 1):
                sub = s[i:j]
                if sub == sub[::-1] and len(sub) >= 2:
                    results.add(sub)

    find_palindromes(text)
    return sorted(results)


if __name__ == "__main__":
    print(all_palindrome_parts_rec("BCDEDCB"))
    print(all_palindrome_parts_rec("ABALOTTOLL"))
    print(all_palindrome_parts_rec("racecar"))
