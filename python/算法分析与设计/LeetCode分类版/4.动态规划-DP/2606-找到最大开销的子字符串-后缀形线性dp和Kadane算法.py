def solution_1(s,chars,vals):
    n=len(s)
    cost={}
    for c,v in zip(chars,vals):
        cost[c]=v
    dp=[0]*n
    first=s[0]
    if first in cost:
        dp[0]=cost[first]
    else:
        dp[0]=ord(first)-ord('a')+1
    for i in range(1,n):
        if s[i] not in cost:
            dp[i]=max(ord(s[i])-ord('a')+1,dp[i-1]+ord(s[i])-ord('a')+1)
        else:
            curr=cost[s[i]]
            dp[i]=max(curr,dp[i-1]+curr)
    return max(max(dp),0)
def solution_2(s,chars,vals):
    cost={char:idx for idx,char in enumerate("abcdefghijklmnopqrstuvwxyz",1)}
    for c,v in zip(chars,vals):
        cost[c]=v
    max_sum=0
    cur_sum=0
    for ch in s:
        if cur_sum<0:
            cur_sum=cost[ch]
        else:
            cur_sum+=cost[ch]
        if cur_sum>max_sum:
            max_sum=cur_sum
    return max_sum
def main():
    s="adaa"
    chars="d"
    vals=[-1000]
    print(solution_1(s,chars,vals))
    print(solution_2(s,chars,vals))
if __name__=="__main__":
    main()