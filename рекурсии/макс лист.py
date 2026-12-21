lst = [1, 6, 7, 199, 2]
n = 1
max_el = 1


def max_lst(lst, n, max_el):
    if n >= len(lst):
        return max_el
    if lst[n] > max_el:
        max_el = lst[n]
    return (max_lst(lst, n + 1, max_el))


print(max_lst(lst, 0, lst[0]))