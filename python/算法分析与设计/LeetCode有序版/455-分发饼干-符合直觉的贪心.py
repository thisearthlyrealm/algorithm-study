g=list(map(int,input().split()))
s=list(map(int,input().split()))
g.sort()
s.sort()
i=0
j=0
ans=0
while i<len(s) and j<len(g):
    if s[i]>=g[j]:
        ans+=1
        i+=1
        j+=1
    else:
        i+=1
print(ans)