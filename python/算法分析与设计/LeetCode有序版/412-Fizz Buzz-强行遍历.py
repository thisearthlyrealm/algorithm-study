n=int(input())
ans=[0]*(n + 1)
for i in range(1, n + 1):
    if i%3==0 and i%5==0:
        ans[i]="Fizz Buzz"
    elif i%3==0:
        ans[i]="Fizz"
    elif i%5==0:
        ans[i]="Buzz"
    else:
        ans[i]=i
print(ans[1:])





