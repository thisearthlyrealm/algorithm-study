class UnionFind:
    def __init__(self,size):
        self.parent=list(range(size))
    def find(self,x):
        if self.parent[x]!=x:
            self.parent[x]=self.find(self.parent[x])
        return self.parent[x]
    def union(self,x,y):
        fx=self.find(x)
        fy=self.find(y)
        if fx==fy:
            return False
        self.parent[fy]=fx
        return True
def kruskal(n,times):
    inf=float('inf')
    edges=[]
    for x,y,d in times:
        u=x-1
        v=y-1
        edges.append((u,v,d))
    edges.sort(key=lambda x:x[2])
    uf=UnionFind(n)
    total_weight=0
    count=0
    for u,v,w in edges:
        if uf.union(u,v):
            total_weight+=w
            count+=1
            if count==n-1:
                break
    if count!=n-1:
        return -1
    return total_weight
def main():
    n=6
    times=[(1,2,1),(1,3,4),(2,3,2),(2,4,5),
           (2,5,7),(3,4,1),(3,6,5),(4,5,3),
           (4,6,4),(5,6,2)]
    ans=kruskal(n,times)
    print(ans)
if __name__=="__main__":
    main()