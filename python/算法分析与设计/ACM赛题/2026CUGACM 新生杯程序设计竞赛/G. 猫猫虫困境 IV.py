import sys
import math
import heapq
def distance(x1,y1,x2,y2):
    dx=abs(x2-x1)
    dy=abs(y2-y1)
    return math.sqrt(dx*dx+dy*dy)
def dijkstra(adj,total_nodes,S,T):
    inf=float('inf')
    dist=[inf]*total_nodes
    dist[S]=0
    heap=[]
    heapq.heappush(heap,(0,S))
    while heap:
        d_u,u=heapq.heappop(heap)
        if u==T:
            break
        if d_u>dist[u]:
            continue
        for v,w in adj[u]:
            if dist[v]>dist[u]+w:
                dist[v]=dist[u]+w
                heapq.heappush(heap,(dist[v],v))
    return dist[T]
def main():
    input=sys.stdin.readline
    n,q,x_res,y_res=map(int,input().split())
    circles=[]
    for _ in range(n):
        cx,cy,r=map(int,input().split())
        circles.append((cx,cy,r))
    total_nodes=n+2
    S=n
    T=n+1
    adj=[[] for _ in range(total_nodes)]
    for i in range(n):
        x1,y1,r1=circles[i]
        for j in range(n):
            if i==j:
                continue
            x2,y2,r2=circles[j]
            d=distance(x1,y1,x2,y2)
            cost=max(0.0,d-r1-r2)
            adj[i].append((j,cost))
    for i in range(n):
        x,y,r=circles[i]
        d=distance(x,y,x_res,y_res)
        cost=max(0,0,d-r)
        adj[i].append((T,cost))
    for _ in range(q):
        sx,sy=map(int,input().split())
        adj[S]=[]
        for i in range(n):
            x,y,r=circles[i]
            d=distance(x,y,sx,sy)
            cost=max(0.0,d-r)
            adj[S].append((i,cost))
        direct_cost=distance(sx,sy,x_res,y_res)
        adj[S].append((T,direct_cost))
        ans=dijkstra(adj,total_nodes,S,T)
        print("{0:.10f}".format(ans))
if __name__=="__main__":
    main()