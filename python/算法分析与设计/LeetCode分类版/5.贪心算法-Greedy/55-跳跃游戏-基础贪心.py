nums=list(map(int,input().split()))
n=len(nums)
ans=0
for i in range(n):
    ans=max(ans,i+nums[i])
    if ans>=n-1:
        print(True)
        break
    if ans<i+1:
        print(False)
        break
