n = 20


def is_febanchi(n):
    chagim = 1
    z = 1
    k = 1

    while chagim != n:
        z, k = k, z + k
        chagim = chagim + 1

    return z


print(is_febanchi(n))