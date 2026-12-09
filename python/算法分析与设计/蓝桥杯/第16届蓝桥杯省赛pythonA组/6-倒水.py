n,k=map(int,input().split())
s=list(map(int,input().split()))
i=0
groups=[[] for x in range(k)]
while i<n:
    t=i%k
    groups[t].append(s[i])
    i+=1
left=0
right=sum(s)//n
ans=0
def check(mid):
    for g in groups:
        m=len(g)
        if sum(g)<mid*len(g):
            return False
        carry=0
        for num in g:
            if num>=mid:
                carry+=num-mid
            else:
                need=mid-num
                if carry<need:
                    return False
                carry-=need
    return True
while left<=right:
    mid=(left+right)//2
    if check(mid):
        ans=mid
        left=mid+1
    else:
        right=mid-1
print(ans)
