class UnionFind:
    def __init__(self,size):
        self.parents=list(range(size))
    def find(self,x):
        if self.parents[x]!=x:
            self.parents[x]=self.find(self.parents[x])
        return self.parents[x]
    def union(self,x,y):
        fx=self.find(x)
        fy=self.find(y)
        if fx==fy:
            return False
        self.parents[fx]=fy
        return True
edges=[[1,2],[1,3],[2,3]]
n=len(edges)
ans=0
lst=UnionFind(n+1)
for i,(x,y) in enumerate(edges):
    fx=lst.find(x)
    fy=lst.find(y)
    if fx==fy:
        ans=i
    else:
        lst.union(x,y)
print(edges[ans])