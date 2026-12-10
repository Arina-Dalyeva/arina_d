from random import randint
mas = [0] * 4
for i in range (len(mas)):
    mas[i] = [0] * 4
print(mas)
for m in range(len(mas)):
    for j in range(len(mas)):
        k = randint(0, 99)
        mas[m][j] = k
print(mas)
for i in range (len(mas)):
    for j in range (len(mas)):
        print(mas[i][j], end= ' ')
    print(' ')


def perevorot_matritcy (mas):
    for i in range(len(mas)//2):
        for j in range(len(mas)//2):
            temp = mas[i][j]
            mas[i][j] = mas[-(j+1)][i]
            mas[-(j+1)][i] = mas[-(i+1)][-(j+1)]
            mas[-(i + 1)][-(j + 1)] = mas[j][-(i+1)]
            mas[j][-(i+1)] = temp
    for i in range(len(mas)):
        for j in range(len(mas)):
            print(mas[i][j], end=' ')
        print(' ')



print(perevorot_matritcy(mas))


























#итьв hlkjjvjvm vmmvjf cjvjv jdjdcm vn n vn nv nvnvnv vnnvvvvvvvnvnvvnvnnvdjjkd;v/.,vvkf/fv.vlof./cvv hvh jkkfgre j/ . g /.,gbg';bgbv/bgb jkl cvxvfffffffffffffffffffffffffffffffvffvsds\vsdvvfsazcvcxxcvcxzvccxcccvczvvbc ccvxzvadfhfhtrfghhgbvbbcvncvcxbxbvc bvfdxv vczbbv(≧∀≦)ゞ(≧∀≦)ゞ(≧∀≦)ゞ(≧∀≦)ゞ(〃￣︶￣)人(￣︶￣〃)(〃￣︶￣)人(￣︶￣〃)（づ￣3￣）づ╭❤️～（づ￣3￣）づ╭❤️～ ghb vf  gfhb print (ghbtfdgthn    ghbdtn
# jkdkc  6767 ) jkvnb ) - -----





