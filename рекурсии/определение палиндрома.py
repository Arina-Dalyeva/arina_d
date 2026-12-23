m = [7, 99, 7]


def palindrom_numbers (m):
    if len(m) == 1:
        return True
    if m[0] == m[-1]:
        return True, palindrom_numbers(m[1:-1:])
    return False


print(palindrom_numbers(m))