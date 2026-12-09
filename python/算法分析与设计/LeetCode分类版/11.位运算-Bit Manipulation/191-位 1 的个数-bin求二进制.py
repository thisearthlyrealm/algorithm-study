from collections import Counter
n=int(input())
a=bin(n)[2:]
curr=Counter(a)
print(curr['1'])