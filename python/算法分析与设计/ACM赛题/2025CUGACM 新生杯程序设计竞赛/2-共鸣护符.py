def gcd(a,b):
    while b!=0:
        a,b=b,a%b
    return a
n=int(input())
for i in range(n):
    l,r=map(int,input().split())
    if (r-l+1)==1:
        print("YES")
        print(l)
    elif (r-l+1)==2:
        print("YES")
        print(r,l)
    elif (r-l+1)==3:
        if r%2!=1:
            print("YES")
            print(r,l+1,l)
        else:
            print("NO")
    else:
        print("NO")
