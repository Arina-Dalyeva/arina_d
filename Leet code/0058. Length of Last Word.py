s = "Hello World"


def lengthOfLastWord(s):
    m = 0
    n = 0
    for i in range(-1, len(s) - 1,-1):
        while s[i] == " ":
            n+=1
        while s[i] != " ":
            m+=1
    return m


print(lengthOfLastWord(s))