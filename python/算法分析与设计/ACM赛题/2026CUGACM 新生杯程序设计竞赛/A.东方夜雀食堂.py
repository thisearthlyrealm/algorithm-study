import sys
from functools import cmp_to_key
def compare(x,y):
    val1=x[1]*y[2]
    val2=x[2]*y[1]
    if val1<val2:
        return -1
    else:
        return 1
def main():
    input=sys.stdin.readline
    n=int(input())
    s=[]
    ans=0
    t=0
    for _ in range(n):
        a,c,b=map(int,input().split())
        s.append((a,c,b))
    s.sort(key=cmp_to_key(compare))
    for a,c,b in s:
        t+=c
        ans+=a-t*b
    print(ans)
if __name__=='__main__':
    main()