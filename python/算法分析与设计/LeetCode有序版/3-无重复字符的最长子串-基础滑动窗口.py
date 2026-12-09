#给定一个字符串 s ，请你找出其中不含有重复字符的 最长 子串 的长度。
s="pwwkew"
def sliding_windows(s):
    ans=0
    curr=''
    j=0
    for j in range(len(s)):
        if s[j] not in curr:
            curr+=s[j]
            ans=max(ans,len(curr))
        else:
            while curr and curr[0]!=s[j]:
                curr=curr[1:]
            curr=curr[1:]
            curr+=s[j]
    return ans
print(sliding_windows(s))