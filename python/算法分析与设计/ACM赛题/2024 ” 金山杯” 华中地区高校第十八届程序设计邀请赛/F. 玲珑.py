MOD=998244353
import sys
def dp_solution(a,total):
    max_sum=total
    dp=[[0]*(max_sum+1) for i in range(max_sum+1)]
    dp[0][0]=1
    for num in a:
        for r in range(max_sum,-1,-1):
            for g in range(max_sum,-1,-1):
                if dp[r][g]==0:
                    continue
                cnt=dp[r][g]
                dp[r+num][g]=(dp[r+num][g]+cnt)%MOD
                dp[r][g+num]=(dp[r][g+num]+cnt)%MOD
                dp[r][g]=(dp[r][g]+cnt)%MOD
    return dp
def count_ans(dp,total):
    ans=0
    for r in range(total+1):
        for g in range(total+1):
            b=total-r-g
            if b<=0 or g<=0 or r<=0:
                continue
            if r+g>b and r+b>g and g+b>r:
                ans=(ans+dp[r][g])%MOD
    return ans
def main():
    input=sys.stdin.readline
    a=int(input())
    s=list(map(int,input().split()))
    total=sum(s)
    dp=dp_solution(s,total)
    ans=count_ans(dp,total)
    print(ans)
if __name__=="__main__":
    main()