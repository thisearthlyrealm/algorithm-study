import sys
def dfs(u,parent,child,opt,a,val,size,delta):
    for v in child[u]:
        if opt[v]==0:
            val[v]=val[u]*a[v]
        else:
            val[v]=val[u]+a[v]
        dfs(v,u,child,opt,a,val,size,delta)
        size[u]+=size[v]
    if u==1:
        return
    if opt[u]==0:
        old_val=val[parent]*a[u]
    else:
        old_val=val[parent]+a[u]
    if opt[u]==0:
        new_val=val[parent]+a[u]
    else:
        new_val=val[parent]*a[u]
    diff_u=new_val-old_val
    total_diff=diff_u
    for v in child[u]:
        if opt[v]==0:
            new_v_val=new_val*a[v]
        else:
            new_v_val=new_val+a[v]
        diff_v=new_v_val-val[v]
        total_diff+=diff_v*size[v]
    delta[u]=total_diff
def main():
    n,q,x0=map(int,sys.stdin.readline().split())
    child=[[] for _ in range(n+1)]
    f_list=list(map(int,input().split()))
    for i in range(n-1):
        son=i+2
        father=f_list[i]
        child[father].append(son)
    opt=[0]*(n+1)
    a=[0]*(n+1)
    for u in range(2,n+1):
        op,num=map(int,input().split())
        opt[u]=op
        a[u]=num
    val=[0]*(n+1)
    val[1]=x0
    size=[1]*(n+1)
    delta=[0]*(n+1)
    dfs(1,-1,child,opt,a,val,size,delta)
    total=sum(val)
    queries=list(map(int,input().split()))
    for u in queries:
        print(total+delta[u])
if __name__=="__main__":
    main()