mas = [[' ' for _ in range(3)] for _ in range(3)]

def check_win():
    for i in range(3):
        if mas[i][0] == mas[i][1] == mas[i][2] != ' ':
            return True
        if mas[0][i] == mas[1][i] == mas[2][i] != ' ':
            return True
    if mas[0][0] == mas[1][1] == mas[2][2] != ' ':
        return True
    if mas[0][2] == mas[1][1] == mas[2][0] != ' ':
        return True
    return False
def print_board():
    for i in range(len(mas)):
        for j in range(len(mas)):
            print('.',mas[i][j], end=' ')
        print()
while True:
    print('Ходят крестики. Напишите, куда вы ходите (индексы от 0 до 2)')
    x = int(input('В какой строчке будет стоять крестик? '))
    y = int(input('В каком столбце будет стоять крестик? '))
    if mas[x][y] == ' ':
        mas[x][y] = 'X'
    print_board()
    print('Ходят нолики. Напишите, куда вы ходите (индексы от 0 до 2)')
    x = int(input('В какой строчке будет стоять нолик? '))
    y = int(input('В каком столбце будет стоять нолик? '))
    if mas[x][y] == ' ':
        mas[x][y] = '0'
        print_board()
    else:
        print('Это место уже занято! Вы пропускаете ход (для простоты кода).')
    if check_win():
        print('Крестики победили!')
        break