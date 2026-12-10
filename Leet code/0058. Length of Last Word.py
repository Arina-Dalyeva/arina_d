
def lengthOfLastWord(s):
    m = 0
    n = 0
    i = -1
    while i>=-len(s) and s[i] == " " and m==0:
        n+=1
        i-=1
    while i>=-len(s) and s[i] != " ":
        m+=1
        i-=1
    return m


print(lengthOfLastWord(s))