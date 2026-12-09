def solutions_1(triangle):
    inf=float('inf')
    n=len(triangle)
    if n==1:
        return min(triangle[0])
    dp=[[inf]*(i+1) for i in range(n)]
    dp[0][0]=triangle[0][0]
    for i in range(1,n):
        for j in range(i+1):
            if j==0:
                dp[i][j]=dp[i-1][j]+triangle[i][j]
            elif j==i:
                dp[i][j]=dp[i-1][j-1]+triangle[i][j]
            else:
                dp[i][j]=min(dp[i-1][j],dp[i-1][j-1])+triangle[i][j]
    return min(dp[n-1])
def main():
    triangle=[[2],[3,4],[6,5,7],[4,1,8,3]]
    print(solutions_1(triangle))
if __name__=='__main__':
    main()