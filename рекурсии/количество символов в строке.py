str = "72, 8, 89, 543, 456, 345, 45"
m = "5"


def kol_vo_el_v_stroke (str, m):
    symma = 0
    i = 0
    if len(str) == 1:
         return 0
    if str[i] == m:
        symma+=1
    return symma + kol_vo_el_v_stroke(str[1::], m)


print(kol_vo_el_v_stroke(str, m))