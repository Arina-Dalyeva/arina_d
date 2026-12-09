
nums_1 = [1, 2, 4, 6]
nums_2 = [1, 4, 7, 8]


def Mrge_sorted_array(nums_1, nums_2):
    nums_3 = [0] * (len(nums_2) + len(nums_1))
    i = 0  
    j = 0
    k = 0
    while i < len(nums_1) and j < len(nums_2):
        if nums_1[i] <= nums_2[j]:
            nums_3[k] = nums_1[i]
            i += 1
        else:
            nums_3[k] = nums_2[j]
            j += 1
        k += 1
        print(nums_3)

    while i < len(nums_1):
        nums_3[k] = nums_1[i]
        i += 1
        k += 1
        print(nums_3)
    while j < len(nums_2):
        nums_3[k] = nums_2[j]
        j += 1
        k += 1
        print(nums_3)
    return nums_3


print(Mrge_sorted_array(nums_1, nums_2))