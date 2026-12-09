intervals=[[1,2],[2,3],[3,4],[1,3]]
intervals.sort(key=lambda x:x[1])
ans=0
pre_r=float('-inf')
for l,r in intervals:
    if l>=pre_r:
        ans+=1
        pre_r=r
print(len(intervals)-ans)