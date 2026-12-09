def create_primes(limit):   #埃氏筛
    is_prime=[False,False]+[True]*(limit-1)
    prime=[]
    for i in range(2,limit+1):
        if is_prime[i]:
            prime.append(i)
            for x in range(2*i,limit+1,i):
                is_prime[x]=False
    return prime,is_prime
def ans(n):
    prime,is_prime=create_primes(n)
    dp=[0]*(n+1)
    for i in range(2,n+1):
        if is_prime[i]:
            dp[i]=1
        else:
            for j in prime:
                if j>i:
                    break
                if dp[i-j]==0:
                    dp[i]=1
                    break
    return dp
n=int(input())
s=[]
for _ in range(n):
    s.append(int(input()))
dp=ans(max(s))
for i in s:
    print(dp[i])