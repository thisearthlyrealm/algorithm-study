import sys
MOD=10**9+10
def simplify_color(c):
    if not c:
        return []
    simplified=[c[0]]
    for color in c[1:]:
        if color!=simplified[-1]:
            simplified.append(color)
    return simplified
def solution_dp(simplified):
    m=len(simplified)
    if m==0:
        return 1
    dp=[0]*(m+1)
    dp[0]=1
    sum_dp={}
    for i in range(1,m+1):
        current_color=simplified[i-1]
        dp[i]=dp[i-1]
        if current_color in sum_dp:
            dp[i]=(dp[i]+sum_dp[current_color])%MOD
        if current_color in sum_dp:
            sum_dp[current_color]=(sum_dp[current_color]+dp[i-1])%MOD
        else:
            sum_dp[current_color]=dp[i-1]%MOD
    return dp[m]%MOD
def main():
    input=sys.stdin.readline
    n=int(input())
    c=list(map(int,input().split()))
    simplified=simplify_color(c)
    print(solution_dp(simplified))
if __name__=="__main__":
    main()