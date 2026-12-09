def manacherss(s):
    n=2*len(s)+1
    ss = ['#' if i%2==0 else s[(i-1)//2] for i in range(n)]
    return ss
def manacher(s):
    ss=manacherss(s)
    n=len(ss)
    p=[0]*n
    c=0
    r=0
    current_len=0
    num=0
    for i in range(n):
        if r>i:
            current_len=min((r-i),p[2*c-i])
        else :
            current_len=1
        while (i+current_len)<n and (i-current_len)>=0 and ss[i+current_len]==ss[i-current_len]:
            current_len+=1
        if i+current_len>r:
            r=i+current_len
            c=i
        p[i]=current_len
    return max(p)-1