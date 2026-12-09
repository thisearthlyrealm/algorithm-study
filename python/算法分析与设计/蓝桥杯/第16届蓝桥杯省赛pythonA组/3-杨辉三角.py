from collections import Counter
def C(r,k):
    result=1
    for add in range(1,k+1):
        result=result*(r-add+1)//add
    return result
n=int(input("请输入"))
f={x:2 for x in range(2,n+1)}
f[2]=1
k=2
while True:
    r=2*k
    if n<C(r,k):
       break
    else:
       while True:
        index=C(r,k)
        if index>n:
           break
        if r==2*k:
            f[index]+=1
        else:
            f[index]+=2
        r+=1
    k+=1
value_n=Counter(f.values())
for i in sorted(value_n.keys()):
   print(f"{i} {value_n[i]}") 
