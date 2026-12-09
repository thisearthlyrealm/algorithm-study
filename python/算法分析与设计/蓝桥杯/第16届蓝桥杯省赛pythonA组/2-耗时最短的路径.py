import heapq
n,m,k=map(int,input().split())
s=[[] for i in range(n+1)]
for _ in range(m):
    u,v,w,si,ei=map(int,input().split())
    s[u].append([v,w,si,ei])
    s[v].append([u,w,si,ei])
INF=float('inf')
dist=[[INF]*(k+1) for _ in range(n+1)]
dist[1][k]=0
heap=[]
heapq.heappush(heap,[0,1,k])
while heap:
    time,u,cnt=heapq.heappop(heap)
    if u==n:
        break
    if time>dist[u][cnt]:
        continue
    for edge in s[u]:
        v,w,si,ei=edge
        if cnt>0:
            new_time=time+w
            new_cnt=cnt-1
            if new_time<dist[v][new_cnt]:
                dist[v][new_cnt]=new_time
                heapq.heappush(heap,[new_time,v,new_cnt])
        if si<=time<=ei:
            new_time=time+w
            if new_time<dist[v][cnt]:
                dist[v][cnt]=new_time
                heapq.heappush(heap,[new_time,v,cnt])
        if time<si:
            new_time=si+w
            if new_time<dist[v][cnt]:
                dist[v][cnt]=new_time
                heapq.heappush(heap,[new_time,v,cnt])
        if time>ei:
            continue
ans=min(dist[n])
print(ans if ans!=INF else -1)