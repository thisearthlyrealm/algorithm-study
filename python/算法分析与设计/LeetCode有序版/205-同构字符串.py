from collections import Counter
s="egg"
t="add"
"""         #不能这样子，这样子无法考虑到字符串的具体结构
s_dict=Counter(s)
t_dict=Counter(t)
s_list=sorted(list(s_dict.values()))
t_list=sorted(list(t_dict.values()))
print(s_list==t_list)
"""
dict_s=dict()
dict_t=dict()
m=len(s)
n=len(t)
if m!=n:
    print(False)
for i in range(n):
    if s[i] not in dict_s:
        dict_s[s[i]]=t[i]
    if t[i] not in dict_t:
        dict_t[t[i]]=s[i]
    if s[i] in dict_s and dict_s[s[i]]!=t[i]:
        print(False)
        exit()
    if t[i] in dict_t and dict_t[t[i]]!=s[i]:
        print(False)
        exit()
print(True)


