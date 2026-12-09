n,m,o=map(int,input().split())
dist=[]
s=0
for _ in range(n):
    l=list(map(int,input().split()))
    dist.append(l)
    s+=l[1]
if s<m:
    print(-1)
else:
    inf=float('inf')
    dp=[[inf] for _ in range(n+1)]
    for d in dist:
        for k in range(1,d[1]+1):
            cost=d[2]*o+k*d[0]+dp[n+1-k]
            dp[k]=min(dp[k],cost)
print(d[m])
