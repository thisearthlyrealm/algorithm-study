nums=list(map(int,input().split()))
ans=[]
def dfs(nums,i,ans):
    if i==len(nums):
        ans.append(nums[:])
        return
    used=set()
    for j in range(i,len(nums)):
        if nums[j] not in used:
            used.add(nums[j])
            nums[i],nums[j]=nums[j],nums[i]
            dfs(nums,i + 1,ans)
            nums[i],nums[j]=nums[j],nums[i]
dfs(nums,0,ans)
print(ans)