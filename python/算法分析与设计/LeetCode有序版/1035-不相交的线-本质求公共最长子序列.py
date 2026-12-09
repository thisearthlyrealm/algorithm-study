nums1=[2,5,1,2,5]
nums2=[10,5,2,1,5,2]
def uncrossed_lines(s,t):#本质是求最长子序列
    m,n=len(s),len(t)
    if m==0 or n==0:
        return 0
    dp=[[0]*(n+1) for _ in range(m+1)]
    for i in range(m-1,-1,-1):
        for j in range(n-1,-1,-1):
            if s[i]==t[j]:
                dp[i][j]=dp[i+1][j+1]+1
            else:
                dp[i][j]=max(dp[i+1][j],dp[i][j+1])
    return dp[0][0]
print(uncrossed_lines(nums1,nums2))
"""
class Solution:
    def maxUncrossedLines(self, nums1: List[int], nums2: List[int]) -> int:
        # 构建以num为key的哈希表
        num_hash_table = defaultdict(list)
        for i,num in enumerate(nums1):
            num_hash_table[num].append(i)

        # 通过哈希表查找 每次查找时间复杂度平均为O(1)
        # 这就使得对比 nums1 和 nums2 的时间复杂度最多为O(n+m)
        # 如果双层循环遍历nums1,nums2 时间复杂度则为O(n*m)
        lis = []
        for num in nums2:
            num_hash_table[num].sort(reverse=True)
            for i in num_hash_table[num]:
                lis.append(i)
        # print(lis)
        return self.lengthOfLISOpt(lis)
    def lengthOfLISOpt(self, nums: list[int]) -> int:
        n = len(nums)
        tails, length = [float('-inf')] * (n + 1), 0
        for num in nums:
            if num > tails[length]:
                length += 1
                tails[length] = num
            elif num < tails[length]:
                pos = bisect_left(tails, num, hi=length)
                tails[pos] = num
        print(tails)
        return length
"""

