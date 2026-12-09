def numbers(n):
    if n==1:
        print(1)
    else:
        print(n)
        numbers(n-1)


#print(numbers(5))


def numbers_1(n):
    if n==1:
        print(n)
    else:
        numbers_1(n-1)
        print(n)


numbers_1(5)
























