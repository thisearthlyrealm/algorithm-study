from datetime import datetime,timedelta
s=datetime(1900,1,1)
t=datetime(9999,1,1)
e=timedelta(days=1)
sum=0
while s<t:
    m=int(s.year)
    M=m//1000+m%1000//100+m%100//10+m%10
    n1=int(s.month)
    n2=int(s.day)
    N=n1//10+n1%10+n2//10+n2%10
    if M==N:
        sum+=1
    s+=e
print(sum)
print(70910)
