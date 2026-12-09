def prim(n,times):
    inf=float('inf')
    dist=[[inf for _ in range(n)]for _ in range(n)]
    for x,y,d in times:
        u=x-1
        v=y-1
        dist[u][v]=d
        dist[v][u]=d
    cnt=[inf]*n
    done=[False]*n
    cnt[0]=0
    ans=0
    while True:
        x=-1
        for i,ok in enumerate(done):
            if not ok and (x<0 or cnt[i]<cnt[x]):
                x=i
        if x<0:
            break
        if cnt[x]==inf:
            return -1
        ans+=cnt[x]
        done[x]=True
        for y in range(n):
            cnt[y]=min(cnt[y],dist[x][y])
    return ans
def main():
    n=6
    times=[(1,2,1),(1,3,4),(2,3,2),(2,4,5),
           (2,5,7),(3,4,1),(3,6,5),(4,5,3),
           (4,6,4),(5,6,2)]
    res=prim(n,times)
    print(res)
if __name__=="__main__":
    main()