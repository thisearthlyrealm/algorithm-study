from collections import defaultdict
d=defaultdict(list)
strs=["eat","tea","tan","ate","nat","bat"]
for i in strs:
    sorted_i=''.join(sorted(i))
    d[sorted_i].append(sorted_i)
print(list(d.values()))
