def lcs(str1, str2):
    if not str1 or not str2:
        return ""
    if str1[-1] == str2[-1]:
        return lcs(str1[:-1], str2[:-1]) + str1[-1]
    option1 = lcs(str1[:-1], str2)
    option2 = lcs(str1, str2[:-1])
    return option1 if len(option1) >= len(option2) else option2


if __name__ == "__main__":
    print(lcs("ABCE", "ZACEF"))
    print(lcs("ABCXY", "XYACB"))
    print(lcs("ABCMIXCHXAEL", "MICHAEL"))
