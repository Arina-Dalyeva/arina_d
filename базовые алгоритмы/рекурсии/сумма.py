def symma(n):
    if n==1:
        return 1
    else:
        return n + symma(n-1)


print(symma(5))


