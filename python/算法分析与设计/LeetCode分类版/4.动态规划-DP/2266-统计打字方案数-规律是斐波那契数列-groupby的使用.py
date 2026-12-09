import sys
from itertools import groupby
MOD=10**9+7
def calculate_3(n):
    if n==0:
        return 1
    elif n==1:
        return 1
    elif n==2:
        return 2
    a,b,c=1,1,2
    for _ in range(3,n+1):
        a,b,c=b,c,(a+b+c)%MOD
    return c
def calculate_4(n):
    if n==0:
        return 1
    elif n==1:
        return 1
    elif n==2:
        return 2
    elif n==3:
        return 4
    a,b,c,d=1,1,2,4
    for _ in range(4,n+1):
        a,b,c,d=b,c,d,(a+b+c+d)%MOD
    return d
def solution(str):
    ans=1
    for ch,s in groupby(str):
        m=len(list(s))
        if ch in "79":
            ans=ans*calculate_4(m)%MOD
        else:
            ans=ans*calculate_3(m)%MOD
    return ans
def main():
    input=sys.stdin.readline
    str=input()
    ans=solution(str)
    print(ans)
if __name__=="__main__":
    main()