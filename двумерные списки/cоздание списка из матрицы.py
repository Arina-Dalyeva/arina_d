from random import randint
mas = [0] * 3
for i in range (len(mas)):
    mas[i] = [0] * 3
print(mas)
for m in range(len(mas)):
    for j in range(len(mas)):
        k = randint(0, 99)
        mas[m][j] = k
print(mas)
for i in range (len(mas)):
    for j in range (len(mas)):
        print(mas[i][j], end= ' ')
    print()


def список_из_матрицы (mas):
    lst = [0] * len(mas)
    for j in range(len(mas[0])):
            maximum = mas[0][0]
            if mas[0][j] > maximum:
                maximum = [0][j]

        lst[0] = maximum


