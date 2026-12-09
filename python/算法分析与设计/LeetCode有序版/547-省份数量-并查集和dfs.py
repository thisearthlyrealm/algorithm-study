from collections import Counter
#运用了并查集方法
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
isConnected=[[1,1,0],[1,1,0],[0,0,1]]
n=len(isConnected)
lst=UnionFind(n)
for i in range(n):
    for j in range(i+1,n):
        if isConnected[i][j]==1:
            lst.union(i,j)
root_list=[lst.find(i) for i in range(n)]
c=Counter(root_list)
print(len(c))
#运用深度优先遍历dfs
"""
cities=len(isConnected)
visited=set()
ans=0
def dfs(i):
    for j in range(cities):
        if isConnected[i][j]==1 and j not in visited:
            visited.add(j)
            dfs(j)
for i in range(cities):
    if i not in visited:
        dfs(i)
        ans+=1
print(ans)
"""
