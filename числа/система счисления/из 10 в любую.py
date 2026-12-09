n = 25
m = 7


def is_perevod_v_lubuy (n, m):
    lst_ostatok = [0]
    if n == 0:
        return 0
    while n > 0:
        z = n%m
        lst_ostatok.append(z)
        n = n//m
    lst_ostatok.pop(0)
    return lst_ostatok[::-1]


print(is_perevod_v_lubuy(n,m))