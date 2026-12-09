from random import randint
lst=[0]*20
for i in range(len(lst)):
    lst[i]= randint(0,30)
print(lst)
def max_el (lst):
    max_el = 0
    for i in range (len(lst)):
        if lst[i] > max_el:
            max_el = lst[i]
            return max_el


print(max_el(lst))
