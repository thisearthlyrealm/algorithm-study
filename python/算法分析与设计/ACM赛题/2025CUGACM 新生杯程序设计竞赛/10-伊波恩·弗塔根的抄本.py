class UnionFind:
    def __init__(self,size):
        self.parents=list(range(size))
    def find(self,x):
        if self.parents[x]!=x:
            self.parents[x]=self.find(self.parents[x])
        return self.parents[x]
    def union(self,x,y):
        fx,fy=self.find(x),self.find(y)
        if fx==fy:
            return False
        else:
            self.parents[fy]=fx
        return True
def main():
    n,m,k=map(int,input().split())
    size=n+m+10
    parent=UnionFind(size)
    edges=[]
    for _ in range(k):
        x,y=map(int,input().split())
        parent.union(x,n+y)
        edges.append((x,y))
    L=[0]*size
    R=[0]*size
    for i in range(1,n+1):
        L[parent.find(i)]+=1
    for i in range(1,m+1):
        R[parent.find(n+i)]+=1
    E=[0]*size
    for x,y in edges:
        E[parent.find(x)]+=1
    total=0
    vis=set()
    for i in range(1,n+1):
        root=parent.find(i)
        if root not in vis:
            vis.add(root)
            total+=L[root]*R[root]-E[root]
    if total%2==1:
        print("Arkham")
    else:
        print("Yightek")
if __name__=="__main__":
    main()