nums=[2,7,9,3,1]
n=len(nums)
if n==0:
    print(0)
if n==1:
    print(nums[0])
else:
    dp=[0]*n
    dp[-1]=nums[-1]
    dp[-2]=max(nums[-2],nums[-1])
    for i in range(n-3,-1,-1):
        dp[i]=max(dp[i+1],nums[i]+dp[i+2])
    print(dp[0])