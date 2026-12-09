s=input()
last={c:i for i,c in enumerate(s)}
start=0
end=0
ans=[]
for i,c in enumerate(s):
    end=max(end,last[c])
    if end==i:
        ans.append(end-start+1)
        start=end+1
print(ans)