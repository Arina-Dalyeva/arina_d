n = 8


def is_prostoe_number (x):
    for i in range(2, x):
        if x % i == 0:
            return False
    return True


def resheto (n):
    lst = [True] * n
    lst[0] = lst[1] = False
    for k in range (2, n):
        if lst[k]:
            for i in range (2*k, n, k):
                lst[i] = False
    return lst

print(resheto(n))

def is_tablichka (n):
    for i in range (n):
        lst =[3]*n
        if lst[i]:
            print(i, '-', 'простое')
        else:
            print('составное')


print(is_tablichka(n))


