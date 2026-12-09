n = 40


def is_febanchi(n):
    if n <= 2:
        return 1
    else:
        return is_febanchi(n - 1) + is_febanchi(n - 2)

print(is_febanchi(n))


