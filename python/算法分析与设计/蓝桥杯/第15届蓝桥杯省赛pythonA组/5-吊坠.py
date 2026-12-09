def f(s):
    m=len(s)
    ss=s+s
    suffix_dict={}
    for i in range(m):
        d=ss[i:i+m]
        for k in range(1,m+1):
            end=d[-k:]
            if k not in suffix_dict:
                suffix_dict[k]=set()
            suffix_dict[k].add(end)
    return suffix_dict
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
        self.parent[fx]=fy
        return True
n,m=map(int,input().split())
s=[input().strip() for _ in range(n)]
suffix_dict=[]
for i in s:
    suffix_dict.append(f(i))
edge=[]
for i in range(n):
    for j in range(i+1,n):
        max_len=0
        for k in range(m,0,-1):
            i_len=suffix_dict[i].get(k)
            j_len=suffix_dict[j].get(k)
            if i_len & j_len:
                max_len=k
                break
        weight=max_len
        edge.append((weight,i,j))
edge.sort(reverse=True,key=lambda x:x[0])
uf=UnionFind(n)
count=0
ans=0
for weight,u,v in edge:
    if uf.union(u,v):
        ans+=weight
        count+=1
    if count==n-1:
        break
print(ans)
        