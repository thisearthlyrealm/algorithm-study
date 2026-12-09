def manacherss(s):
    n=2*len(s)+1
    ss = ['#' if i%2==0 else s[(i-1)//2] for i in range(n)]
    return ss
def prefixsum(ss):
    n=len(ss)
    t=[0]*(n+1)
    for i in range(n):
        t[i+1]=t[i]+(1 if ss[i]==1 else 0)
    return t
def manacher(s):
    ss=manacherss(s)
    pre=prefixsum(ss)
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
        if ss[i]!=1:
            cnt = pre[i+current_len-1] - pre[i-current_len+1]
            num = max(num, cnt)
    return num
s=list(map(int,input().split()))
num=manacher(s)
print(sum(s)-(num//2))
