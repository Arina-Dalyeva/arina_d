x = 4


def is_mnogiteli (x):
    lst = []
    n = 2
    while x >1:
        if x%n==0:
            lst.append(n)
            x = x//n
        else:
            n+=1
    return lst


print(is_mnogiteli(x))