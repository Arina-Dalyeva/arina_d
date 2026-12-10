x = 16


def is_prostoe_number (x):
    for i in range(2, x):
        if x % i == 0:
            return False
        else:
            return True


def find_next_simple (x):
    z = x + 1
    f = x - 1
    print(is_prostoe_number(z))
    print(is_prostoe_number(f))
    while True:
        if is_prostoe_number(z):
            return z
        elif is_prostoe_number(f):
            return f
        else:
            z+=1
            f-=1


print(find_next_simple(x))