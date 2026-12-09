nums=list(map(int,input().split()))
nums.sort()
ans=[]
n=len(nums)
def dfs(nums,index,path):
    if index==n:
        ans.append(path[:])
        return
    x=nums[index]
    path.append(x)
    dfs(nums,index+1,path)
    path.pop()
    index+=1
    while index<n and nums[index]==x:
        index+=1
    dfs(nums,index,path)
dfs(nums,0,[])
print(ans)