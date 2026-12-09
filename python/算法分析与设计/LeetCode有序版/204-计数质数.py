n=int(input())
def prime(n):               #埃氏筛筛选质数！！！
    if n<2:
        return []
    is_prime=[True]*(n+1)
    is_prime[0]=is_prime[1]=False
    for i in range(2,int(n**0.5)+1):
        if is_prime[i]:
            for j in range(i*i,n+1,i):
                is_prime[j]=False
    primes=[i for i,x in enumerate(is_prime) if x if i<n]
    return primes
print(len(prime(n)))


