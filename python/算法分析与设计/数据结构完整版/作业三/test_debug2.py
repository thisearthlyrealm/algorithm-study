# 本实验test_debug2.py旨在了解单元测试的基本概念并练习和实践。练习如何使用测试框架（如 unittest）编写一个函数的单元测试用例，以验证函数的正确性。
# 进一步练习调试技巧，识别和修复代码中的错误，确保函数能够正确处理输入并返回预期结果。
# 作者：邵泉森、郭艳(guoyan49@cug.edu.cn)
# 日期：2023-2-21、2024-11-3

import unittest # 测试框架

def sort_and_remove_multiples_of_three(num):
    # 将num列表从小到大冒泡排序，并移除所有能被3整除的数，包括正数、负数和0。
    # 例如，给定num = [3,6,4,5,9,10,12,15],
    # 首先，排序后的列表为[3,4,5,6,9,10,12,15]
    # 然后删除所有3的倍数，最终结果为[4,5,10]
    for i in range(len(num)):
        count = 0
        for j in range(len(num)-1-i):
            if num[j] > num[j+1]:
                num[j], num[j+1] = num[j+1], num[j]
                count += 1
        if count == 0:
            break
    num1=num.copy()
    for p in num1:
        if p % 3 == 0:
            num.remove(p)
    return num

class Test_sort_and_remove_multiples_of_three(unittest.TestCase):
    def test(self):
        nums = [3,6,4,5,9,10,12,15]
        result = sort_and_remove_multiples_of_three(nums)
        self.assertEqual(result,[4,5,10])

if __name__ == '__main__':
    unittest.main()