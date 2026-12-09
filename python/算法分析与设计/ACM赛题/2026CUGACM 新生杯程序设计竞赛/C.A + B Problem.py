import sys
import math
def solution(x):
    for i in range(2,math.isqrt(x)+1):
        if x%i==0:
            return i,x-i
    return -1
def main():
    input=sys.stdin.readline
    n=int(input())
    ans=solution(n)
    if ans==-1:
        print(-1)
    else:
        print(ans[0],ans[1])
if __name__=="__main__":
    main()