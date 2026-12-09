def matreshka(n):
    if n==1:
        print('Матрешка')
    else:
        print('Верх матрешки', n)
        matreshka(n-1)
        print('Низ матрешки', n)


print(matreshka(5))