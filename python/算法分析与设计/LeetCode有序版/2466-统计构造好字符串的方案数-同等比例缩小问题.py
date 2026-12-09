import sys
MOD=10**9+7
def solution_1(low,high,a,b):
    dp=[0]*(high+1)
    dp[0]=1
    ans=0
    for i in range(high+1):
        if i+a<=high:
            dp[i+a]=(dp[i+a]+dp[i])%MOD
        if i+b<=high:
            dp[i+b]=(dp[i+b]+dp[i])%MOD
    pre_sum=[0]*(high+1)
    pre_sum[0]=dp[0]
    for i in range(1,high+1):
        pre_sum[i]=(pre_sum[i-1]+dp[i])%MOD
    return (pre_sum[high]-pre_sum[low-1]+MOD)%MOD
def main():
    input=sys.stdin.readline
    low,high,zero,one=(map(int,input().split()))
    ans1=solution_1(low,high,zero,one)
    print(ans1)
if __name__=="__main__":
    main()