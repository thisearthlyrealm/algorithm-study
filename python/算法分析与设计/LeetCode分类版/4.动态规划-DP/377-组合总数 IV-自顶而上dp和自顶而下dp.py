from functools import cache
def solution_1(nums,target):
    dp=[0]*(target+1)
    dp[0]=1
    for i in range(1,target+1):
        for j in nums:
            if i-j>=0:
                dp[i]+=dp[i-j]
    return dp[-1]

def solution_2(nums,target):
    @cache
    def dfs(n):
        if n==0:
            return 1
        return sum(dfs(n-x) for x in nums if x<=n)
    return dfs(target)
def main():
    nums=[1,2,3]
    target=4
    ans1=solution_1(nums,target)
    ans2=solution_2(nums,target)
    print(ans1)
    print(ans2)
if __name__=="__main__":
    main()