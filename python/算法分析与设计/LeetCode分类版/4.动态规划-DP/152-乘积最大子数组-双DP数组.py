nums=[2,3,-2,4]
def max_Product_Subarray(s):#考虑到列表中可能有负数，所以不能单纯用一个最大值dp数组来储存数值，必须还要加上最小值的DP数组
    n=len(s)
    if n==0:
        return 0
    max_dp=[0]*n
    min_dp=[0]*n
    max_dp[0]=min_dp[0]=s[0]
    for i in range(1,n):
        max_dp[i]=max(s[i],max_dp[i-1]*s[i],min_dp[i-1]*s[i])
        min_dp[i]=min(s[i],max_dp[i-1]*s[i],min_dp[i-1]*s[i])
    return max(max_dp)
print(max_Product_Subarray(nums))