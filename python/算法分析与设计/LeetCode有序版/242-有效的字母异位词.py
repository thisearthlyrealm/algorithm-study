from collections import Counter
s="anagram"
t="nagaram"
print(Counter(s)==Counter(t))
"""
def judge_str(a,b):
    sorted_a=''.join(sorted(a))
    sorted_b=''.join(sorted(b))
    return sorted_a==sorted_b
"""