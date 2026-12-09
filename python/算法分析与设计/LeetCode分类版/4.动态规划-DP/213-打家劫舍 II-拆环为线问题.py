nums=[1,2,3,1]
if len(nums)==1:
    print(nums[0])
    exit()
def rob_linear(nums):#对于线性成环的问题，可以考虑主函数分割，将原环问题拆成两个线性问题
    n=len(nums)
    if n==0:
        return 0
    if n==1:
        return nums[-1]
    else:
        dp=[0]*n
        dp[-1]=nums[-1]
        dp[-2]=max(nums[-2],nums[-1])
        for i in range(n-3,-1,-1):
            dp[i]=max(dp[i+1],nums[i]+dp[i+2])
        return dp[0]
print(max(rob_linear(nums[1:]),rob_linear(nums[:-1])))