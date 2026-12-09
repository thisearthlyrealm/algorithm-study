import math
def ans(s):
    return (1+s)*s/2
n=int(input())
s=int(math.sqrt(2*n))
while ans(s)<n:
    s+=1
print(s)