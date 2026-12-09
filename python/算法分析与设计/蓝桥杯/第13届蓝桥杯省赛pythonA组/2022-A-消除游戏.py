def delete(s):
    ends=set()
    for i in range(1,len(s)-1):
        if s[i]==s[i-1] and s[i]!=s[i+1]:
          ends.add(i)
          ends.add(i-1)
        if s[i]!=s[i-1] and s[i]==s[i+1]:
          ends.add(i)
          ends.add(i+1)
    ends = list(reversed(sorted(ends)))
    for x in reversed(ends):
        if x<len(s):
           del s[x]
    return s
s=list(input().strip())
while True:
    prev_len=len(s)
    s=delete(s)
    if len(s) == prev_len or len(s) <= 2:
        break
print("EMPTY" if len(s)==0 else s)