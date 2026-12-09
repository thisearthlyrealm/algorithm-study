n=int(input())
t=24*60*60*1000
s=n%t//1000
hour=s//3600
minute=s%3600//60
second=s%60
print(f"{hour:02d}:{minute:02d}:{second:02d}")