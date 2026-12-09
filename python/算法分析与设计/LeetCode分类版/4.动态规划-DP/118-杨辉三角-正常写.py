numRows=30
ans=[[1]]
if numRows==1:
    print(ans)
    exit()
for i in range(1,numRows):
    pre=ans[i-1]
    curr=[1]
    for j in range(1,len(pre)):
        curr.append(pre[j-1]+pre[j])
    curr.append(1)
    ans.append(curr)
print(ans)
"""
numRows=30
ans=[[1]]
if numRows==1:
    print(ans)
if numRows==2:
    print(ans.append([1,1]))
for i in range(1,numRows):
    pre=ans[i-1]
    curr=[1]
    for j in range(1,len(pre)):
        pre.append(ans[i-1][j-1]+ans[i-1][j])
        pre.append(1)
        ans.append(pre)
print(ans)
"""