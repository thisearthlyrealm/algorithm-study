"""
def judge(s):
    if s==1:
        return 0
    if s%2==0:
        i=3
        while i<=s:
            if s%i==0:
                return 0
            else:
                i+=2
        return 1
    return 0
ans=0
for i in range(len(s)):
    ans+=judge(s[i])
print(ans)
"""
#没有仔细分析题意：一个偶数如果没有奇数因子，则证明其是2的幂
n=int(input())
s=list(map(int,input().split()))
ans=0
for x in s:
    if x>0 and x&(x-1)==0:
        ans+=1
print(ans)