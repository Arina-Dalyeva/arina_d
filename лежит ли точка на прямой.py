k = 1
b = 0
x = 5
y = 4


def pramay (k, b, x, y):
    if k*x + b <= y:
        return True
    else:
        return False


print(pramay(k, b, x, y))