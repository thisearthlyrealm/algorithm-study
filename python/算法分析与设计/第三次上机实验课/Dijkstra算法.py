from heapq import heappush, heappop
def dijkstra_1(dist,n,k):
    inf=float('inf')
    cnt=[inf]*n
    pre=[-1]*n
    cnt[k-1]=0
    heap=[]
    heappush(heap,(0,k-1))
    while heap:
        current_dis,x=heappop(heap)
        if current_dis>cnt[x]:
            continue
        for y in dist[x]:
            if dist[x][y]==inf:
                continue
            new_dis=current_dis+dist[x][y]
            if new_dis<cnt[y]:
                cnt[y]=new_dis
                pre[y]=x
                heappush(heap,(new_dis,y))
    ans=max(cnt)
    return ans,pre
def dijkstra_2(dist,n,k):
    inf=float('inf')
    done=[False]*n
    cnt=[inf]*n
    cnt[k-1]=0
    while True:
        x=-1
        for i,ok in enumerate(done):
            if not ok and (x<0 or cnt[i]<cnt[x]):
                x=i
        if x<0:
            break
        if cnt[x]==inf:
            break
        done[x]=True
        for y in range(n):
            if dist[x][y]!=inf:
                new_dist=cnt[x]+dist[x][y]
                if new_dist<cnt[y]:
                    cnt[y]=new_dist
    return cnt
def reconstruct(pre,t):
    path=[]
    while t!=-1:
        path.append(t)
        i=pre[t]
    return path[::-1]
