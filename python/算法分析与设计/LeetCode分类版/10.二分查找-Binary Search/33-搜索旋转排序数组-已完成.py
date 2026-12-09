"""
nums=list(map(int,input().split()))
target=int(input())
shu=-1
for i in nums:
    if i==target:
        shu=nums.index(i)
print(shu)
"""            #直接暴力计算也行
nums=list(map(int,input().split()))
target=int(input())
left,right=0,len(nums)-1
while left<=right:
    mid=(left+right)//2
    if nums[mid]==target:
        print(mid)
        break
    if nums[mid]>=nums[left]:
        if nums[left]<=target<nums[mid]:
            right=mid-1
        else:
            left=mid+1
    else:
        if nums[mid]<target<nums[right]:
            left=mid+1
        else:
            right=mid-1
print(-1)


