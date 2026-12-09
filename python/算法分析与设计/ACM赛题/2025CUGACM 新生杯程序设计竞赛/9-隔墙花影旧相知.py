from math import sqrt
def get_factors(n):
    factors_set=set()
    for i in range(1,int(sqrt(n))+1):
        if n%i==0:
            factors_set.add(i)
            factors_set.add(n//i)
    return factors_set
def main():
    m=int(input())
    s=get_factors(m)
    ans=0
    for x in s:
        if x+1 in s:
            ans+=1
    print(ans)
if __name__=="__main__":
    main()