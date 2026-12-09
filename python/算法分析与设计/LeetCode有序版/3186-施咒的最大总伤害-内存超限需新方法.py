import sys
def solution(power):
    n=max(power)
    s=[0]*(n+1)
    for i in power:
        s[i]+=i
    dp=[0]*(n+1)
    dp[0]=0
    dp[1]=s[1]
    dp[2]=max(s[1],s[2])
    for i in range(3,n+1):
        dp[i]=max(dp[i-3]+s[i],dp[i-1])
    return dp[-1]
def main():
    power=[7,1,6,6]
    ans=solution(power)
    print(ans)
if __name__=="__main__":
    main()