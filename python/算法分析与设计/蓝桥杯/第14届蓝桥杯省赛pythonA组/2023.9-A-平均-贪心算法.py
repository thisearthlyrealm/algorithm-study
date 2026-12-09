n=int(input("请输入"))
numbers=[[] for i in range(n)]
for i in range(n):
    a,b=map(int,input("请输入").split())
    numbers[a].append(b)
ans=0
k=10//n
for i in range(n):
    ls=sorted(numbers[i])
    ans+=sum(ls[:-k])
print(ans)