n=12321
if n<0:
    print(False)
    exit()
s=str(n)
print(s==s[::-1])
"""          #manacher算法的演绎，不适合这题，适合在无序字符串中寻找最大回文字串
def pre_manacher(s):
    n=2*len(s)+1
    ss=['#' if i%2==0 else s[(i-1)//2] for i in range(n)]
    return ss
def manacher(s):
    ss=pre_manacher(s)
    n=len(ss)
    p=[0]*n
    curr_len=0
    c=r=0
    for i in range(n):
        mirror=2*c-i
        if i<r:
            curr_len=min(p[mirror],r-i)
        else:
            curr_len=1
        while i+curr_len<n and i-curr_len>=0 and ss[i+curr_len]==ss[i-curr_len]:
            curr_len+=1
        if i+curr_len>r:
            r=i+curr_len
            c=i
        p[i]=curr_len
    return max(p)-1
"""


