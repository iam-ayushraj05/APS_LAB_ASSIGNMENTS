def compare_versions(version1, version2):
    parts1 = list(map(int, version1.split(".")))
    parts2 = list(map(int, version2.split(".")))
    while len(parts1) < 3:
        parts1.append(0)
    while len(parts2) < 3:
        parts2.append(0)
    for a, b in zip(parts1, parts2):
        if a < b:
            return "<"
        elif a > b:
            return ">"
    return "="


if __name__ == "__main__":
    print(compare_versions("1.11.17", "2.3.5"))
    print(compare_versions("3.1", "2.4"))
    print(compare_versions("7.2.71", "7.2.71"))
