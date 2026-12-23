lst = [72, 8, 89, 543, 456, 345, 45]


def symma_spiske (lst):
    if len(lst) == 1:
         return lst[0]
    symma = lst[0]
    return symma + symma_spiske(lst[1::])


print(symma_spiske(lst))