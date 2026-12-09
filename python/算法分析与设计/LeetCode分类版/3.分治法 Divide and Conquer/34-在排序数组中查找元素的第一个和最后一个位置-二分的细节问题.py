nums=list(map(int,input().split()))
target=int(input())
if not nums:
    print(-1,-1)
    exit()
left,right=0,len(nums)-1
l,r=0,len(nums)-1
ans=[]
while left<right:
    mid=(left+right)//2
    if nums[mid]<target:
        left=mid+1
    else:
        right=mid
ans.append(left)
while l<r:
    mid=(l+r+1)//2
    if nums[mid]<=target:
        l=mid
    else:
        r=mid-1
ans.append(r)
print(ans)