class BuggyList:

    def __init__(self, defaltcapacity = 2):
        # 创建一个空列表。
        self.items = [None] * defaltcapacity  # 初始化列表的容量为defaltcapacity
        self.size = 0 # 初始化元素数量为0

    def __len__(self):
        # 返回列表中的项数。
        return self.size

    def is_empty(self):
        # 判断列表空否，空列表返回True，否则返回False。
        return self.size == 0

    def is_full(self):
        # 判断列表满否，满返回True，否则返回False。
        return self.size == len(self.items)

    def resize(self, newcapacity):
        # 将列表的内部数组调整为目标newcapacity容量。
        if (newcapacity <= 0):
            raise ValueError("数组容量非法：newcapacity 必须大于 0")

        # 如果新容量与当前容量相同，直接返回，无需处理
        if newcapacity == len(self.items):
            return None

        # 创建一个新的列表，并将旧列表的元素复制到新列表中
        newarray = [None] * newcapacity  # 创建一个新的容量为capacity的列表
        for i in range(self.size): # 将旧列表的元素复制到新列表中
            newarray[i] = self.items[i]

        self.items = newarray # 更新内部数组引用

        print(f"数组已调整为新容量：{newcapacity}. 当前元素个数：{self.size}") # 调试信息（可选，用于开发阶段）

    def append(self,x):
        if self.is_full():
            self.resize(len(self.items)*2)
        # 在列表尾部插入x。
        self.items[self.size] = x
        self.size += 1

    def getLast(self):
        # 返回列表表尾元素引用的对象。
        return self.items[self.size - 1]

    def __getitem__(self, i):
        # 返回列表第i项(0 是表头)元素引用的对象。
        if not isinstance(i, int):
            raise TypeError("列表索引必须是整数")
        if i < 0: # 支持负数索引
            i += self.size
        return self.items[i]

    def pop(self):
        # 从列表表尾删除元素并返回已删除的元素引用的对象。
        if self.size==0:
            raise IndexError("pop from empty list")
        x = self.getLast() # 获取列表最后一个元素
        self.items[self.size - 1] = None  # 删除最后一个元素引用
        self.size -= 1 # 更新列表的元素数量
        if self.size > 0 and self.size < len(self.items) // 4 and len(self.items) > 2:
            # 将容量缩减为当前容量的1/2
            new_capacity = max(2, len(self.items) // 2)
            self.resize(new_capacity)
        return x

    def __str__(self):
        # 提供列表的字符串表示。当对象被打印或需要以字符串形式表示时，会调用此方法。
        return 'ArrayList[' + ', '.join(str(self.items[x]) for x in range(self.size)) + ']'

import unittest
import random

class test_BuggyList(unittest.TestCase):

    def test_ThreeAppendThreePop(self):
        # 第一个比较测试示例：
        # 比较测试：将待测试的实现与基准实现/已有的正确结果/手动计算的预期结果进行比较，以进行算法实现的验证。
        # 下面我们将BuggyList与python内置的list进行比较测试
        print("---- 前台: test_ThreeAppendThreePop ----")
        correct = list()
        broken = BuggyList(4)

        # 在列表中按顺序添加元素
        correct.append(5)
        correct.append(10)
        correct.append(15)

        # 在BuggyList对象中按顺序添加元素
        print("append(5)")  # 输出调试信息
        broken.append(5)
        print("append(10)")  # 输出调试信息
        broken.append(10)
        print("append(15)")  # 输出调试信息
        broken.append(15)


        # 比较两个列表的长度
        print("len()")  # 输出调试信息
        self.assertEqual(len(correct), len(broken),"len 操作结果不一致")

        # 比较两个列表在执行pop操作后得到的元素是否一致
        print("pop()")  # 输出调试信息
        self.assertEqual(correct.pop(), broken.pop(),"pop 操作结果不一致")
        print("pop()")  # 输出调试信息
        self.assertEqual(correct.pop(), broken.pop(),"pop 操作结果不一致")
        print("pop()")  # 输出调试信息
        self.assertEqual(correct.pop(), broken.pop(),"pop 操作结果不一致")

    def test_randomized_append_len_getitem(self):
        # 第二个比较测试示例
        # 随机比较测试：在比较测试的过程中被测试的操作和所使用的参数均随机生成，以确保测试的多样性和全面性。
        # 随机测试 BuggyList 和 Python 内置列表的行为一致性。通过随机生成的操作，测试 append、len 和 __getitem__ 的正确性和异常处理能力。
        print()
        print("---- 前台: test_randomized_append_len_getitem ----")

        correct = list() # 基准实现（Python内置列表）
        broken = BuggyList() # 被测试对象（BuggyList 实现）
        operations = ['append', 'len', '__getitem__']

        N = 100 # 随机测试的操作次数
        for _ in range(N):
            operationNumber = random.randint(0, 2) # 随机选择操作类型，0表示append，1表示len，2表示__getitem__
            if (operations[operationNumber] == 'append'): # append 操作
                randVal = random.randint(0, 100) # 随机生成一个值
                correct.append(randVal)
                print(f"{_}:append({randVal})")  # 输出调试信息
                broken.append(randVal)
            elif (operations[operationNumber] == 'len'): # len 操作
                expected_value  = len(correct)
                actual_value  = len(broken)
                print(f"{_}:len -> {actual_value}") # 输出调试信息
                self.assertEqual(actual_value , expected_value , "len 操作结果不一致") # 比较correct和broken的长度是否一致
            else: #__getitem__ 操作
                length = len(correct)   # 获取列表长度
                if length == 0:  # 如果长度为 0，跳过 __getitem__ 测试
                    print(f"{_}: __getitem__ 跳过测试（列表为空）")
                    continue
                i = random.randint(0, length-1)  # 随机生成索引
                # 该测试验证 broken[i] 的行为是否与基准实现 correct[i] 一致。
                print(f"{_}:__getitem__({i}) -> ",end='')  # 输出调试信息

                expected_value = correct[i] # 访问正确实现的列表的值
                actual_value = broken[i] # 访问 BuggyList 的值
                print(actual_value)

                # 验证correct和broken返回值是否一致
                self.assertEqual(actual_value, expected_value, "__getitem__ 操作结果不一致")

        print("随机测试完成：append, len, __getitem__ 操作均通过验证。")

unittest.main()
