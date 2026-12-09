"""
class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s = "".join(filter(str.isalnum, s)).lower()   一次性消除其他字符
        reversed_s = clean_s[::-1]       直接翻转
        return reversed_s == clean_s     比较字符，输出结果
   """
import re
s=input()
s=s.lower()
s=re.sub(r'[^a-z]','',s)
s=s.replace(" ","")
i=0
j=len(s)-1
while i<j:
    if s[i]!=s[j]:
        print(False)
        break
    i+=1
    j-=1
if i==j:
    print(True)
