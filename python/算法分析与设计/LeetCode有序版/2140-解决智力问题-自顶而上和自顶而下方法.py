from functools import cache
def solution_1(arr):
    n=len(arr)
    @cache
    def dfs(i):
        if i>=n:
            return 0
        do=arr[i][0]+dfs(i+arr[i][1]+1)
        skip=dfs(i+1)
        return max(do,skip)
    return dfs(0)
def solution_2(arr):
    n=len(arr)
    dp=[0]*(n+1)
    for i,(points,brainpower) in enumerate(arr):
        dp[i+1]=max(dp[i+1],dp[i])
        j=min(i+brainpower+1,n)
        dp[j]=max(dp[j],dp[i]+points)
    return dp[-1]
def main():
    questions=[[3,2],[4,3],[4,4],[2,5]]
    ans1=solution_1(questions)
    ans2=solution_2(questions)
    print(ans1)
    print(ans2)
if __name__=="__main__":
    main()