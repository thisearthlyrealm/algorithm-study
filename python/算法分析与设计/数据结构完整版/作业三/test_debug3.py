# 本实验test_debug3.py旨在了解和练习"单步跳过"功能。
# 学习如何对多个函数（如sumOfElementwiseMaxes()及其调用的 max()、add()、arrayMax()和arraySum()等函数）
# 进行集成测试，以确保它们之间的交互正常，并验证所有调用和数据传递的正确性与可靠性。
# 作者：Jush Hug、郭艳(guoyan49@cug.edu.cn)
# 日期：2023-2-10、2024-11-4

import unittest # 测试框架
import sys



def add(a:int, b:int)->int:
    # 返回整数a和整数b的和。不要单步执行此函数。
    # 整型最大值
    MAX_INT = sys.maxsize   # 32位系统：2^31 - 1 = 0x7FFFFFFF
    # 根据最大整数动态计算 MASK
    MASK = 1 << (MAX_INT.bit_length()+1) # 2^32 = 0x100000000
    # 整型最小值
    MIN_INT = MAX_INT + 1  # 使用补码表示（最高位是符号位）：负数是通过将其绝对值取反并加 1 得到的。-2^31

    # 如果你正在进入此功能，请单击“退出”按钮，因为你不会学到任何东西。
    while b != 0: # 进位结果若不为 0 ，一直循环执行位运算       
        carry = (a & b) << 1 # 计算a 和 b 的进位        
        a = (a ^ b) % MASK # 使用位异或运算(^)计算当前和（不带进位）， 取余范围限制在 [0, 2^32-1] 范围内
        b = carry % MASK  # 更新进位 b，并取模 MASK以防止超出范围
    return a if a <= MAX_INT else ~((a % MIN_INT) ^ MAX_INT) 
    # https://cloud.tencent.com/developer/article/1658227

def arrayMax(a:list, b:list)->list:
    # 返回一个新列表，其中的每个元素是a[i]和b[i]的较大值。如果列表a与b的长度不一致，则返回空列表。
    # 例如：如果 a = [1,-10,3]， 且 b = [0,20,5]，
    # 则此函数将返回[1,20,5]，因为：
    # 1 是 1 和 0 的较大值，20 是 -10 和 20 的较大值，5 是 3 和 5 的较大值。
    if (len(a) != len(b)):
        print("错误！数组不匹配!")
        return None
    returnArray = [None]*len(a)
    for i in range(len(a)):
        biggerValue = max(a[i], b[i])
        returnArray[i] = biggerValue

    return returnArray

def arraySum(x:list)->int:
    # 返回列表x中所有元素相加的总和
    return sum(x)

def sumOfElementwiseMaxes(a:list, b:list)->int:
    # 返回列表a和b的对应元素的最大值之和。例如，
    # 如果a=[2,0,10,14]且b=[-5,5,20,30],
    # 那么结果应为 max(2, -5) + max(0, 5) + max(10, 20) + max(14, 30) = 2+5+20+30 = 57。
    maxes = arrayMax(a, b)
    sumofMaxes = arraySum(maxes)
    return sumofMaxes


class Test_sumOfElementwiseMaxes(unittest.TestCase):
    def test_1(self):
        a = [1, 11, -1, -11]
        b = [3, -3, 2, -1]
        self.assertEqual(sumOfElementwiseMaxes(a, b),15)

    def test_2(self):
        a=[2,0,10,14]
        b=[-5,5,20,30]
        self.assertEqual(sumOfElementwiseMaxes(a, b),57)

if __name__ == '__main__':
    unittest.main()