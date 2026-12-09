s = "r"


def lengthOfLastWord(s):
    m = 0
    n = 0
    i = -1
    while s[i] == " " and m==0 and i<=len(s)-1:
        n+=1
        i-=1
    while s[i] != " " and i<=len(s)-1:
        m+=1
        i-=1
    return m


print(lengthOfLastWord(s))