#a + b = (a ^ b) + 2 * (a & b)
def solution(s,x):
    if s<x:
        return -1
    elif (s-x)%2!=0:
        return -1
    else:
        carry=(s-x)//2
        if (carry&x)!=0:
            return -1
        else:
            a=carry
            b=carry+x
            return a,b
def main():
    S,X=map(int,input().split())
    res=solution(S,X)
    if res==-1:
        print(-1)
    else:
        a=res[0]
        b=res[1]
        print(a,b)
if __name__=="__main__":
    main()