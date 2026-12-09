import math
def prime_factors(n):
    lst=[]
    i=2
    while i<math.sqrt(n+1):
        while n%i==0:
            lst.append(i)
            n=n//i
        i+=1
    if n>1:
        lst.append(n)
    return lst
def get_factors(n):
    lst=prime_factors(n)
    s={1}
    for i in lst:
        temp=set()
        for j in s:
            temp.add(i*j)
        s.update(temp)
    return s
def answer(n):
    s=get_factors(n)
    ans=0
    for k1 in s:
        for k2 in s:
            if n%(k1*k2)==0:
                ans+=1
    return ans
print(answer(2021041820210418 ))
