n = 25


def is_perevod (n):
    lst_ostatok = [0]
    if n == 0:
        return 0
    while n >= 1:
        m = n%2
        lst_ostatok.append(m)
        n = n//2
    lst_ostatok.pop(0)
    return lst_ostatok[::-1]


print(is_perevod(n))