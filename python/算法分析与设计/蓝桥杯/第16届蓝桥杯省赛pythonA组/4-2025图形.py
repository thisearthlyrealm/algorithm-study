h,w=map(int,input().split())
s=((w+h)//4)+1
i=0
j=0
t='2025'
while i<s:
    t=t+'2025'
    i+=1
a=0
b=w
while j<h:
    print(t[a:b])
    a+=1
    b+=1
    j+=1
