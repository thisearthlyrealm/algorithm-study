"""           #暴力解法
nums=[-2,1,-3,4,-1,2,1,-5,4]
def pre_sum(nums):
    n=len(nums)
    sum=[0]*n
    sum[0]=nums[0]
    for i in range(1,n):
        sum[i]=sum[i-1]+nums[i]
    return sum
def add_max(nums):
    sum=pre_sum(nums)
    n=len(nums)
    dp=[float('-inf')]*n
    for i in range(n):
        for j in range(i):
            dp[i]=max(dp[i],sum[i]-sum[j],sum[i])
    return max(dp)
print(add_max(nums))
"""
"""         #Kadane 算法
size=len(nums)
pre=0
res=nums[0]
for i in range(size):
    pre=max(nums[i],pre+nums[i])
    res=max(res,pre)
print(res)
"""
nums=[5,4,-1,7,8]
n=len(nums)
dp=[0]*n
dp[0]=nums[0]
for i in range(1,n):
    dp[i]=max(nums[i],dp[i-1]+nums[i])
print(dp)
print(max(dp))