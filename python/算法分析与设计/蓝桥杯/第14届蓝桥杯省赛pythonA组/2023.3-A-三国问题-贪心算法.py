n=int(input("请输入"))
a=list(map(int,input().split()))
b=list(map(int,input().split()))
c=list(map(int,input().split()))
A=sorted([a[i]-b[i]-c[i] for i in range(n)],reverse=True)
B=sorted([b[i]-a[i]-c[i] for i in range(n)],reverse=True)
C=sorted([c[i]-a[i]-b[i] for i in range(n)],reverse=True)
ans,res_a,res_b,res_z,sum_a,sum_b,sum_c=0,0,0,0,0,0,0,
for i in range(n):
    sum_a,sum_b,sum_c=sum_a+A[i],sum_b+B[i],sum_c+C[i]
    res_a=res_b=res_c=i+1
    if sum_a>0:
        ans=max(ans,res_a)
    if sum_b>0:
        ans=max(ans,res_b)
    if sum_c>0:
        ans=max(ans,res_c)
    else:
        break
print(ans if ans else -1)

