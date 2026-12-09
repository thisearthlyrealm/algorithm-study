from heapq import heappush,heappop
times = [[2,1,1],[2,3,1],[3,4,1]]
n=int(input())
k=int(input())
#朴素Dijkstra（适用于稠密图）
inf=float('inf')
dist=[[inf for _ in range(n)]for _ in range(n)]
for x,y,d in times:
    dist[x-1][y-1]=d
cnt=[inf]*n
done=[False]*n
ans=cnt[k-1]=0
while True:
    x=-1
    for i,ok in enumerate(done):
        if not ok and (x<0 or cnt[i]<cnt[x]):
            x=i
    if x<0:
        print(ans)
        break
    if cnt[x]==inf:
        print(-1)
        break
    ans=cnt[x]
    done[x]=True
    for y in range(n):
        cnt[y]=min(cnt[y],cnt[x]+dist[x][y])
"""        #堆优化 Dijkstra（适用于稀疏图）
def dijkstra(dist,n,k):
    inf=float('inf')
    cnt=[inf]*n
    cnt[k-1]=0
    heap=[]
    heappush(heap,(0,k-1))
    while heap:
        current_dis,x=heappop(heap)
        if current_dis>cnt[x]:
            continue
        for y in range(n):
            if dist[x][y]==inf:
                continue
            new_dis=current_dis+dist[x][y]
            if new_dis<cnt[y]:
                cnt[y]=new_dis
                heappush(heap,(cnt[y],y))
    ans=max(cnt)
    return ans
"""
