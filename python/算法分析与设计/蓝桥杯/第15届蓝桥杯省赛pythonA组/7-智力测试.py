import bisect
mod=1000000007
N=100002
M=200002
def lsh(a):     #离散化处理，对于一些极大数据，且与数据具体数值无关是，可用离散化处理数据，降低运行消耗
    l=len(a)
    t=sorted(set(a))
    for k in range(l):
        a[k]=bisect.bisect_left(t,a[k])
    return a
n,m,t=map(int,input().split())
r=list(map(int,input().split()))
c=list(map(int,input().split()))
r,c=lsh(r),lsh(c)
a=[0]*N
b=[0]*N
for i in r:
    a[i]+=1
for i in range(1,n):
        a[i]*=a[i-1]
for j in c:
    b[j]+=1
for j in range(1,m):
        b[j]*=b[j-1]
def qpow(a,pw):
    b=1
    while pw>0:
        if pw&1==1:
            b=b*a%mod
        a=a*a%mod
        pw=pw>>1
    return b
f=[]
def pre():
    f.append(1)
    for i in range(1,M):
        f.append((f[i-1]*i)%mod)
def C(n,k):
    return f[n]*qpow((f[k]*f[n-k])%mod,mod-2)
pre()
while t>0:
    sr,sc,tr,tc=map(int,input().split())
    sr-=1
    sc-=1
    tr-=1
    tc-=1
    if r[tr]<r[sr] or c[tc]<c[sc]:
        print(0)
    elif r[sr]==r[tr] and c[sc]==c[tc]:
        print(1 if sr==tr and sc==tc else 0)
    else:
        x=r[tr]-r[sr]
        y=c[tc]-c[sc]
        if sr==tr:
            v=1
        else:
            v=a[r[tr]-1]//a[r[sr]]%mod
        if sc==tc:
            w=1
        else:
            w=b[c[tc]-1]//b[c[sc]]%mod
        print(C(x+y,x)*v*w%mod)
    t-=1