nums=list(map(int,input().split()))
target=int(input())
ans=[]
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]+nums[j]==target:
            ans.append(i)
            ans.append(j)
print(ans)