def solutions_1(matrix):
    m=len(matrix)
    n=len(matrix[0])
    dp=[[0]*n for _ in range(m)]
    for j in range(n):
        dp[0][j]=matrix[0][j]
    for i in range(1,m):
        for j in range(n):
            if j==0:
                dp[i][j]=min(dp[i-1][j],dp[i-1][j+1])+matrix[i][j]
            elif j==n-1:
                dp[i][j]=min(dp[i-1][j-1],dp[i-1][j])+matrix[i][j]
            else:
                dp[i][j]=min(dp[i-1][j-1],dp[i-1][j],dp[i-1][j+1])+matrix[i][j]
    return min(dp[m-1])
def main():
    matrix=[[2,1,3],[6,5,4],[7,8,9]]
    ans1=solutions_1(matrix)
    print(ans1)
if __name__=="__main__":
    main()