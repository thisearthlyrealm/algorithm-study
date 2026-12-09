def c(a,b):
    if b>a//2:
        b=a-a//2
    s1=a
    s2=b
    while b>1:
        a-=1
        b-=1
        s1*=a
        s2*=b
    return s1//s2
n=int(input())
flag=0
if n==1:
    flag=1
    print("1")
else:
    for i in range(2,100000000):
        if flag or c(i,2)>n:
            break
        for j in range(2,i//2+1):
            if c(i,j)>n:
                break
            if c(i,j)==n:
                flag=1
                print(i*(i+1)//2+j+1)
                break
if flag==0:
    print((n*(n+1)//2)+2)
