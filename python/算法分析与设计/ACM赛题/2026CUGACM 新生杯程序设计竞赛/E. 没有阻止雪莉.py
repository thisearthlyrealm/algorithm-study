import sys
from collections import deque
def solution(n,k,x,q):
    inf=float('inf')
    dist=[-1]*(n+10)
    bad=[False]*(n+10)
    for i in q:
        bad[i]=True
    q=deque()
    dist[1]=0
    q.append(1)
    while q:
        u=q.popleft()
        if u==k:
            return dist[u]
        for v in [u-1,u+1,u+x[u-1]]:
            if 0<=v<=n and not bad[v] and dist[v]==-1:
                dist[v]=dist[u]+1
                q.append(v)
    return -1
def main():
    input=sys.stdin.readline
    n,k,q=map(int,input().split())
    x=list(map(int,input().split()))[:n]
    Q=list(map(int,input().split()))[:q]
    ans=solution(n,k,x,Q)
    print(ans)
if __name__=="__main__":
    main()