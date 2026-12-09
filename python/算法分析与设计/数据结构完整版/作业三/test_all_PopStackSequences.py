# 本实验test_all_PopStackSequences.py旨在了解和练习栈的特征。
# 作者：郭艳(guoyan49@cug.edu.cn)、黎卓武
# 日期：2022-4-5、2024-11-7

from pythonds.basic import Stack
from itertools import permutations
import unittest

# 假设插入栈的元素顺序是lst
# 并且插入和删除操作可以以任意方式进行
# （例如，可以进行一次插入后一次删除、两次插入后一次删除、三次插入后两次删除，等等），
# 直到所有元素都被删除。
# 该函数返回所有可能的出栈序列列表。
def all_PopStackSequences(lst: list):
    if lst == []:
        return []
    length = len(lst)
    possible_lst = []
    def generate(stack, remaining, output):
        if not remaining and not stack:
            possible_lst.append(tuple(output))
            return
        if stack:
            generate(stack[:-1], remaining, output + [stack[-1]])
        if remaining:
            generate(stack + [remaining[0]], remaining[1:], output)
    generate([], lst, [])
    return possible_lst


class Test_all_PopStackSequences(unittest.TestCase): 
    # 提供的all_PopStackSequences()测试用例
    def test_1(self):
        actural = sorted(all_PopStackSequences(['a','b','c']))
        expected = [('a','b','c'),('a','c','b'),('b','a','c'),('b','c','a'),('c','b','a')]
        self.assertEqual(actural, expected)
    # 请在下面设计你自己的测试用例。
    def test_2(self):
        actural = sorted(all_PopStackSequences(['a','b','c','d']))
        expected = [('a','b','c','d'),('a','b','d','c'),('a','c','b','d'),('a','c','d','b'),('a','d','c','b'),
            ('b','a','c','d'),('b','a','d','c'),('b','c','a','d'),('b','c','d','a'),('b','d','c','a'),
            ('c','b','a','d'),('c','b','d','a'),('c','d','b','a'),('d','c','b','a')]
        self.assertEqual(actural, expected)
if __name__ == '__main__':
    unittest.main()