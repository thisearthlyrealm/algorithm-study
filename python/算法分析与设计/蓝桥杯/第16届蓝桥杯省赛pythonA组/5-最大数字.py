import sys
from functools import cmp_to_key
sys.set_int_max_str_digits(1000000)
n=int(input())
def binary(x):
    t=format(x,'b')
    return str(t)
s=['']*(n+1)
for i in range(n):
    s[i+1]=binary(i+1)
s.sort(key=cmp_to_key(lambda a,b:1 if a+b<b+a else -1))
ans=''
print(int(''.join(s),2))