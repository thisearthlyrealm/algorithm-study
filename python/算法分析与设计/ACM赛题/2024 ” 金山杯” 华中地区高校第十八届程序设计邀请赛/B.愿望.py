import sys
def read_input():
    input=sys.stdin.readline
    n,m=map(int,input().split())
    degree=[0]*(n+1)
    adj=[[] for _ in range(n+1)]
    for _ in range(n-1):
        u,v=map(int,input().split())
        adj[u].append(v)
        adj[v].append(u)
        degree[u]+=1
        degree[v]+=1
    return n,m,adj,degree
def find_max_degree_root(n,degree):
    root=1
    max_deg=0
    for i in range(1,n+1):
        if degree[i]>max_deg:
            max_deg=degree[i]
            root=i
    return root
def assign_value(n,root,adj):
    ans=[0]*(n+1)
    cnt=0
    stack=[(root,0,False)]
    while stack:
        u,fa,visited=stack.pop()
        if visited:
            if u==root:
                ans[u]=n-2
            continue
        stack.append((u,fa,True))
        for v in reversed(adj[u]):
            if v!=fa:
                stack.append((v,u,False))
                ans[v]=cnt
                cnt+=1
    return ans
def main():
    n,m,adj,degree=read_input()
    root=find_max_degree_root(n,degree)
    ans=assign_value(root,root,adj)
    print(''.join(map(str,ans[1:n+1])))
if __name__=="__main__":
    main()