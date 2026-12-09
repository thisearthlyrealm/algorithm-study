from functools import cache
def solutions_1(arr):
    n=len(arr)
    @cache
    def dfs(i,j):
        if i<0:
            return float('-inf')
        if j==0:
            return max(dfs(i-1,0),0)+arr[i]
        ans1=dfs(i-1,0)
        ans2=dfs(i-1,1)+arr[i]
        return max(ans1,ans2)
    return max((max(dfs(i,0),dfs(i,1)) for i in range(n)))
def solutions_2(arr):
    n=len(arr)
    dp=[[float('-inf')]*2 for _ in range(n)]
    dp[0][0]=arr[0]
    for i in range(1,n):
        dp[i][0]=max(dp[i-1][0],0)+arr[i]
        dp[i][1]=max(dp[i-1][0],dp[i-1][1]+arr[i])
    ans=float('-inf')
    for i in range(n):
        ans=max(ans,dp[i][0],dp[i][1])
    return ans
def main():
    arr1=[1,-2,0,3]
    arr2=[1,-2,-2,3]
    print(solutions_1(arr1))
    print(solutions_1(arr2))
    print(solutions_2(arr1))
    print(solutions_2(arr2))
if __name__=="__main__":
    main()
