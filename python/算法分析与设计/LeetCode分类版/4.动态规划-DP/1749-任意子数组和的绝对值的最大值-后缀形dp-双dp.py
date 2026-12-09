def solutions_1(nums):
    n=len(nums)
    max_dp=[0]*n
    min_dp=[0]*n
    max_dp[0]=min_dp[0]=nums[0]
    for i in range(1,n):
        max_dp[i]=max(nums[i],max_dp[i-1]+nums[i],
                      min_dp[i-1]+nums[i])
        min_dp[i]=min(nums[i],min_dp[i-1]+nums[i],
                      max_dp[i-1]+nums[i])
    return max(max(max_dp),abs(min(min_dp)))
def main():
    nums=[1,-3,2,3,-4]
    ans1=solutions_1(nums)
    print(ans1)
if __name__=="__main__":
    main()