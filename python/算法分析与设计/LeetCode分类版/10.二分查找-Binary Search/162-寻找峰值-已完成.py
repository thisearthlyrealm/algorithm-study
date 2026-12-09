nums=list(map(int,input().split()))
left,right=-1,len(nums)
while left+1<right:
    mid=(left+right)//2
    if nums[mid]>nums[mid+1]:
        right=mid
    else:
        left=mid
print(right)
