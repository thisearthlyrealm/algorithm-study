def nums_6(s):
    t=str(s)
    num=0
    for c in t:
        if c=='6':
            num+=1
    return num
n=int(input())
s=list(map(int,input().split()))
group = [0] * 7
for i in s:
    res=nums_6(i)
    if res>=6:
        group[6]+=1
    else:
        group[res]+=1
ans = 0
ans+=group[6]
count = min(group[5], group[1])
ans += count
group[5] -= count
group[1] -= count
group[4] += group[5]
count = min(group[4], group[1] // 2)
ans += count
group[4] -= count
group[1] -= 2 * count
count = min(group[4], group[2])
ans += count
group[4] -= count
group[2] -= count
group[3] += group[4]
count = min(group[3], group[2], group[1])
ans += count
group[3] -= count
group[2] -= count
group[1] -= count
count = group[3] // 2
ans += count
group[3] -= count * 2
group[2] += group[3]
ans += group[2] // 3
print(ans)


    