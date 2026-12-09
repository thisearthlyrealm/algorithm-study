import sys
def solution(n,cost):
    inf=float('inf')
    dp=[inf]*(n+1)
    dp[0]=0
    dp[1]=dp[0]+cost[1-1]+1
    dp[2]=min(dp[0]+cost[2-1]+2**2,dp[1]+cost[2-1]+1**2)
    for i in range(3,n+1):
        dp[i]=min(dp[i-3]+cost[i-1]+3**2,
                  dp[i-2]+cost[i-1]+2**2,
                  dp[i-1]+cost[i-1]+1**2)
    return dp[n]
def main():
    input=sys.stdin.readline
    n=4
    cost=[5,1,6,2]
    ans1=solution(n,cost)
    print(ans1)
if __name__=="__main__":
    main()
