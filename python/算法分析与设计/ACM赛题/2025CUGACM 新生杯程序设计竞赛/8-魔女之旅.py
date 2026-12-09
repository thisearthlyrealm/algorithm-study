from collections import deque
def main():
    n,L,R=map(int,input().split())
    a=list(map(int,input().split()))
    left=min(a)
    right=max(a)
    ans=0
    while left<=right:
        mid=(left+right)//2
        if check(a,mid,L,R):
            ans=mid
            left=mid+1
        else:
            right=mid-1
    print(ans)
def check(a,x,L,R):
    n=len(a)
    s=[0]*(n+1)
    for i in range(1,n+1):
        s[i]=s[i-1]+a[i-1]-x
    return sliding_window(s,a,L,R)
def sliding_window(s,a,L,R):
    n=len(a)
    q=deque()
    for i in range(1,n+1):
        if i>=L:
            while q and s[i-L]<=s[q[-1]]:
                q.pop()
            q.append(i-L)
        while q and q[0]<(i-R):
            q.popleft()
        if q:
            if s[i]-s[q[0]]>=0:
                return True
    return False

if __name__=="__main__":
    main()