points=[[1,2],[3,4],[5,6],[7,8]]
points.sort(key=lambda x:x[1])
ans=0
pre_r=float('-inf')
for l,r in points:
    if l>pre_r:
        pre_r=r
        ans+=1
print(ans)
