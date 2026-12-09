"""
import sys
input=sys.stdin.read
data=input().split()
ptr=0
n=int(data[ptr])
ptr+=1
a=[0]*(n+2)
total=0
for i in range(1,n+1):
    a[i]=int(data[ptr])
    total+=a[i]
    ptr+=1
m=int(data[ptr])
ptr+=1
diff=[0]*(n+2)
for _ in range(m):
    l=int(data[ptr])
    r=int(data[ptr+1])
    ptr+=2
    diff[l]^=1
    diff[r+1]^=1
cnt=0
sub=0
for i in range(1,n+1):
    cnt^=diff[i]
    if cnt==1:
        sub+=a[i]
print(total-2*sub)
"""
n=int(input())
a=list(map(int, input().split()))
m=int(input())
diff=[0]*(n+2)
for _ in range(m):
    l,r=map(int,input().split())
    diff[l]^=1
    diff[r+1]^=1
total=sum(a)
cnt=0
sub=0
for i in range(1, n+1):
    cnt^=diff[i]
    if cnt==1:
        sub+=a[i]
print(total-2*sub)