nums=list(map(int,input().split()))
ans=[]
def dfs(nums,index,path):
    ans.append(path.copy())
    for i in range(index,len(nums)):
        path.append(nums[i])
        dfs(nums,i+1,path)
        path.pop()
dfs(nums,0,[])
print(ans)
