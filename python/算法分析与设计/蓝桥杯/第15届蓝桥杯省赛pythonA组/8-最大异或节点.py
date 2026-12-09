import sys
class TreeNode:
    def __init__(self):
        self.node=[None,None]
        self.is_num=False
        self.cnt=0
    def insert(self,n):
        current=self
        for i in range(31,-1,-1):
            c=(n>>i)&1
            if current.node[c] is None:
                current.node[c]=TreeNode()
            current=current.node[c]
            current.cnt+=1
        current.is_num=n
    def query(self,s):
        current=self
        for i in range(31,-1,-1):
            c=(s>>i)&1
            if current.node[c^1] is not None and current.node[c^1].cnt>0:
                current=current.node[c^1]
            else:
                current=current.node[c]
        return current.is_num^s
    def remove(self,s):
        current=self
        for i in range(31,-1,-1):
            c=(s>>i)&1
            if current.node[c] is None or current.node[c].cnt==0:
                return
            current=current.node[c]
            current.cnt-=1
input = sys.stdin.readline
n=int(input())
n1=list(map(int,input().split()))
n2=list(map(int,input().split()))
ans=0
tree=TreeNode()
g=[[] for _ in range(n)]
for x in n1:
    tree.insert(x)
for i,f in enumerate(n2):
    if f!=-1:
        g[i].append(f)
        g[f].append(i)
for i,x in enumerate(n1):
    for j in g[i]:
        tree.remove(n1[j])
    tree.remove(x)
    ans=max(ans,tree.query(x))
    for j in g[i]:
        tree.insert(n1[j])
    tree.insert(x)
print(ans)