def get_length(active):
    ans=[]
    length=0;
    for i in range(n):
        if active[i]==1:
            length+=1
        else:
            if length!=0:
                ans.append(length)
                length=0
    if length!=0:
        ans.append(length)
    return ans
def check(active,m,k):
    length=get_length(active)
    length.sort(reverse=True)
    return sum(length[:m+1])>=k
n,m,k=map(int,input().split())
a=list(map(int,input().split()))
b=[(a[i],i) for i in range(n)]
b.sort()
active=[0]*n
ans=float('inf')
l=0
for r in range(n):
    pos=b[r][1]
    active[pos]=1
    while check(active,m,k):
        ans=min(ans,b[r][0]-b[l][0])
        active[b[l][1]]=0
        l+=1
print(ans)