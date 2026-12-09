mas = [0] * 11
for i in range (len(mas)):
    mas[i] = [0] * 11
print(mas)
mas[2][2] = (".")
mas[2][3] = (".")
mas[4][6] = (".")
mas[4][5] = (".")
mas[8][8] = (".")
mas[7][8] = (".")
mas [4][1] = (".")
mas [4][2] = (".")
print(mas)
for i in range (len(mas)):
    for j in range (len(mas)):
        print(mas[i][j], end= ' ')
    print()
def rasstavka_tochek (mas):
    for j in range (1, len(mas)-1, 1):
        for i in range (1, len(mas)-1, 1):
            if mas[i][j] == ("."):
                if mas[i+1][j+1] != ("."):
                    mas[i-1][j-1] = ("x")
                if mas[i+1][j+1] != ("."):
                    mas[i-1][j] = ("x")
                if mas[i+1][j+1] != ("."):
                    mas[i][j-1] = ("x")
                if mas[i+1][j+1] != ("."):
                    mas[i+1][j] = ("x")
                if mas[i+1][j+1] != ("."):
                    mas[i][j+1] = ("x")
                if mas[i+1][j+1] != ("."):
                    mas[i-1][j + 1] = ("x")
                if mas[i+1][j+1] != ("."):
                    mas[i][j-1] = ("x")
                if mas[i+1][j+1] != ("."):
                    mas[i+1][j-1] = ("x")
                if mas[i+1][j+1] != ("."):
                    mas[i+1][j+1] = ("x")
                if mas[i+1][j+1] != ("."):
                    mas[i+1][j+1] = ("x")
    return mas


print(rasstavka_tochek(mas))
for i in range (len(mas)):
    for j in range (len(mas)):
        print(mas[i][j], end= ' ')
    print()



















