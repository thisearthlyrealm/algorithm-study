# 本实验test_debug1.py旨在了解和练习调试、断点和"单步执行"功能的使用方法。
# 学习如何对一个函数（如divideThenRound()）进行全面的单元测试，以确保其正确性和可靠性。
# 作者：Jush Hug、郭艳(guoyan49@cug.edu.cn)
# 日期：2024-10-24

import unittest # 测试框架
import sys # sys.maxsize
from decimal import Decimal, ROUND_HALF_UP

def divideThenRound(top, bottom):
    if bottom==0:
        raise ValueError("除数不能是0") 
    else:
        quotient = top // bottom 
        yushu=abs(top % bottom)
        panding=abs(bottom)/2  
        if  quotient>=0 and yushu>=panding:
            result=quotient+1
        if  quotient>=0 and yushu<panding:
            result=quotient
        if quotient<0 and yushu>panding:
            result=quotient+1
        if quotient<0 and yushu<=panding:
            result=quotient
    return result

INT_MAX = sys.maxsize # sys.maxsize 在 Python 中通常表示系统上最大整数的大小。在 64 位系统上，它的值是 2^63 - 1（即 9223372036854775807）。
INT_MIN = -sys.maxsize - 1 # 这是 64 位有符号整数的最小值，-9223372036854775808。

class Test_divideThenRound(unittest.TestCase): #提供的divideThenRound()测试用例
    def test_TypeError(self): # 类型错误检测
        invalid_inputs = [
            ("string", True),             # 字符串和布尔值
            ([1, 2], (1, 2)),             # 列表和元组
            ({1, 2}, None),               # 集合和 None
            ({1: 'A', 2: "B"}, range(10)) # 字典和 range 对象
        ]
        for top, bottom in invalid_inputs:
            with self.assertRaises(TypeError): # top和bottom只能是int或float类型，否则抛出类型异常：raise TypeError("必须是数字")
                divideThenRound(top, bottom)

    def test_Regular(self): # 普通测试
        t = 10
        b = 2
        result = divideThenRound(t, b)
        self.assertEqual(result, 5)
        self.assertEqual(divideThenRound(9, 4), 2)

    def test_SpecialFractions(self): # 特殊分数
        # python unittest 中的 subTest 允许在一个测试方法中分多个小测试运行，每个子测试相互独立。
        with self.subTest("Rounding for positive numbers"): # 正数四舍五入
            self.assertEqual(divideThenRound(1, 2), 1)
        
        with self.subTest("Rounding for negative numbers"): # 负数四舍五入
            self.assertEqual(divideThenRound(-1, 2), -1)
        
        with self.subTest("Testing the value 0.49"): # 测试0.49
            self.assertEqual(divideThenRound(49, 100), 0)
        
        with self.subTest("Testing the value 0.51"): # 测试0.51
            self.assertEqual(divideThenRound(51, 100), 1)
        
        with self.subTest("Testing the value 1/3"): # 测试1/3
            self.assertEqual(divideThenRound(1, 3), 0)
        
        with self.subTest("Testing the value 2/3"): # 测试2/3
            self.assertEqual(divideThenRound(2, 3), 1)
        
        with self.subTest("Testing the value 1/4"): # 测试1/4
            self.assertEqual(divideThenRound(1, 4), 0)

        with self.subTest("Testing the value 3/4"): # 测试3/4
            t3 = 3
            b3 = 4
            result = divideThenRound(t3, b3)
            self.assertEqual(result, 1)

    def test_VerySmallNumbers(self): # 极小数情况,极限值测试主要考察大整数的溢出情况，而极小数值的测试则更关注小数的舍入规则。所以，即使已经测试了正负极限值（如 INT_MAX 和 INT_MIN），仍然需要测试极小数值的情况
        self.assertEqual(divideThenRound(-1, 1000000), 0)
        self.assertEqual(divideThenRound(1, 1000000), 0)

    def test_BoundaryCases_for_dividend_and_divisor(self): # 被除数和除数的边界情况
        with self.subTest("Divisor equals 0"): # 除数为0
            with self.assertRaises(ValueError): # 除数不能是0，否则抛出值异常：raise ValueError("...")
                divideThenRound(2, 0)
        with self.subTest("Dividend equals 0"): # 被除数为0
            self.assertEqual(divideThenRound(0, 2), 0)
        with self.subTest("Divisor and Dividend equal 0"): # 除数和被除数为0
            with self.assertRaises(ValueError):
                divideThenRound(0, 0)

    def test_Combination_positive_and_negative(self): # 正负数组合
        self.assertEqual(divideThenRound(9, 2), 5)
        self.assertEqual(divideThenRound(-9, 2), -5)
        self.assertEqual(divideThenRound(9, -2), -5)
        self.assertEqual(divideThenRound(-9, -2), 5)

    def test_Maximum_positive_and_negative_limit_values(self): # 正负极限值
        with self.subTest("When the dividend is the maximum positive integer"): # 被除数为最大正整数
            self.assertEqual(divideThenRound(INT_MAX, 1), INT_MAX)
            self.assertEqual(divideThenRound(INT_MAX, INT_MAX - 1), 1)
            self.assertEqual(divideThenRound(INT_MAX, INT_MIN), -1)
    
        with self.subTest("When the dividend is the maximum negative integer"): # 被除数为最大负整数
            self.assertEqual(divideThenRound(-sys.maxsize - 1, -1), 9223372036854775808)
            self.assertEqual(divideThenRound(INT_MIN, 1), INT_MIN)
            self.assertEqual(divideThenRound(INT_MIN, INT_MAX), -1)
    
        with self.subTest("When the divisor is maximum positive integer"): # 除数为最大正整数,可能结果非常接近0
            self.assertEqual(divideThenRound(0, INT_MAX), 0)
            self.assertEqual(divideThenRound(1, INT_MAX), 0)
            self.assertEqual(divideThenRound(-1, INT_MAX), 0)
            self.assertEqual(divideThenRound(INT_MAX - 1, INT_MAX), 1)
            self.assertEqual(divideThenRound(INT_MAX, INT_MAX), 1)
    
        with self.subTest("When the divisor is the maximum negative integer"): # 除数为最大负整数，可能结果非常接近0
            self.assertEqual(divideThenRound(0, INT_MIN), 0)
            self.assertEqual(divideThenRound(1, INT_MIN), 0)
            self.assertEqual(divideThenRound(-1, INT_MIN), 0)
            self.assertEqual(divideThenRound(INT_MIN, INT_MIN), 1)
            self.assertEqual(divideThenRound(INT_MIN + 1, INT_MIN), 1)
    
    def test_Decimal_rounding(self):# 小数四舍五入
        with self.subTest("Rounding for positive numbers"): # 正数四舍五入
            self.assertEqual(divideThenRound(3, 2), 2)
    
        with self.subTest("Rounding for negative numbers"): # 负数四舍五入
            self.assertEqual(divideThenRound(-3, 2), -2)
    
        with self.subTest("Values very close to integers"): # 接近整数的值
            self.assertEqual(divideThenRound(7, 4), 2)
            self.assertEqual(divideThenRound(-7, 4), -2)

if __name__ == '__main__':
    unittest.main()
