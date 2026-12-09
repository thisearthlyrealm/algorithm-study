nums=list(map(int,input().split()))
nums.sort()
ans1=[]
ans2=[]
n=len(nums)
def dfs(nums, index, path):
    ans1.append(path.copy())
    for i in range(index, len(nums)):
        path.append(nums[i])
        dfs(nums, i + 1, path)
        path.pop()
dfs(nums, 0, [])
print(ans1)
def dfs2(nums,index,path):
    if index==len(nums):
        ans2.append(path[:])
        return
    x=nums[index]
    path.append(x)
    dfs2(nums,index+1,path)
    path.pop()
    index+=1
    while index<len(nums) and nums[index]==x:
        index+=1
    dfs2(nums,index,path)
dfs2(nums,0,[])
print(ans2)