point=[[0,0],[2,2],[3,10],[5,2],[7,0]]
n=len(point)
inf=float('inf')
def manhattan(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])
dist=[[inf for _ in range(n)]for _ in range(n)]
for i in range(n):
    for j in range(i,n):
        dist[i][j]=manhattan(point[j],point[i])
        dist[j][i]=dist[i][j]
def prim(dist):
    cnt=[inf]*n
    done=[False]*n
    ans=cnt[0]=0
    for _ in range(n):
        x=-1
        for i,ok in enumerate(done):
            if not ok and (x<0 or cnt[i]<cnt[x]):
                x=i
        if cnt[x]==inf:
            return -1
        done[x]=True
        ans+=cnt[x]
        for y in range(n):
            if not done[y]:
                cnt[y]=min(cnt[y],dist[x][y])
    return ans
print(prim(dist))