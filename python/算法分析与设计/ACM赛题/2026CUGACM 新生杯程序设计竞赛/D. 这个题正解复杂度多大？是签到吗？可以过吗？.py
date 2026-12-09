import sys
from collections import defaultdict
import math
def prime_factors(n):
    factors=defaultdict(int)
    while n%2==0:
        factors[2]+=1
        n=n//2
    for i in range(3,math.isqrt(n)+1,2):
        while n%i==0:
            factors[i]+=1
            n=n//i
    if n>1:
        factors[n]+=1
    return factors
def main():
    input=sys.stdin.readline
    n=int(input())
    factors=prime_factors(n)
    lst=list(factors.values())
    for i in lst:
        if i%2!=0:
            print("NO")
            exit()
    print("YES")
if __name__=="__main__":
    main()
