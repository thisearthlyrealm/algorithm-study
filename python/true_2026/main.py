def solution(a,n):
    if n==5:
        return sum(a)
    ans=0
    cnt=0
    l=0
    minq=deque();
T=int(input())
ans=[]
for i in range(T):
    n=int(input())
    a=list(map(int,input().split()))
    cnt=solution(a,n)
    ans.append(cnt)
print(ans)