import unittest
import BuggyList #要测试的代码
import random
class test_BuggyList(unittest.TestCase):
    def test_ThreeAppendThreePop(self): 
            # 第一个UnitTest示例
            # 定向测试（非随机测试）
            correct = list()
            broken = BuggyList.BuggyList()

            # 在列表中按顺序添加元素
            correct.append(5)
            correct.append(10)
            correct.append(15)
            
            # 在BuggyList对象中按顺序添加元素
            broken.append(5)
            broken.append(10)
            broken.append(15)

            # 比较两个列表的长度
            self.assertEqual(len(correct), len(broken))

            # 比较两个列表在执行pop操作后得到的元素是否一致
            self.assertEqual(correct.pop(), broken.pop())
            self.assertEqual(correct.pop(), broken.pop())
            self.assertEqual(correct.pop(), broken.pop())

    def test_randomized_append_len(self):
        # 第二个UnitTest示例
        # 随机测试：测试过程中被测试的操作和所使用的参数均随机生成，以确保测试的多样性和全面性。
        correct = list()
        broken = BuggyList.BuggyList()

        N = 500 #随机测试500个操作       
        for _ in range(N):
            operationNumber = random.randint(0, 2) # 随机选择操作，0表示append，1表示len，2表示__getitem__
            if (operationNumber == 0):
                # append 操作               
                randVal = random.randint(0, 100) # 随机生成一个值      
                correct.append(randVal)
                print("append(" + str(randVal) + ")")  # 输出调试信息
                broken.append(randVal)                
            elif (operationNumber == 1):
                # len 操作
                a = len(correct)
                print("len:" + str(a)) # 输出调试信息
                b = len(broken)                
                self.assertEqual(a, b) # 比较correct和broken的长度是否一致
            else: #__getitem__ 操作
                length = len(correct)   # 获取列表长度
                if length == 0:  # 如果长度为 0，跳过 __getitem__ 测试
                    print("__getitem__ 跳过测试（列表为空）")
                    continue
                i = random.randint(0, length-1)  # 随机生成索引
                # 该测试验证 broken[i] 的行为是否与基准实现 correct[i] 一致。
                print(f"__getitem__({i}) -> ",end='')  # 输出调试信息

                expected_value = correct[i] # 访问正确实现的列表的值
                actual_value = broken[i] # 访问 BuggyList 的值
                print(actual_value)

                # 验证correct和broken返回值是否一致
                self.assertEqual(actual_value, expected_value, "__getitem__ 操作结果不一致")

    def test_randomized(self):
         # 完成你的任务一：
         # 全面随机测试BuggyList的append、len、getLast、__getitem__和pop
         # 请用你的代码段替换掉下面这条语句。
        correct = list()
        broken = BuggyList.BuggyList()
        N = 5000 #随机测试500个操作       
        for _ in range(N):
            operationNumber = random.randint(0, 4) # 随机选择操作，0表示append，1表示len，2表示__getitem__
            if (operationNumber == 0):
                # append 操作               
                randVal = random.randint(0, 100) # 随机生成一个值      
                correct.append(randVal)
                broken.append(randVal)
                print("append(" + str(randVal) + ")")  # 输出调试信息
                

            elif (operationNumber == 1):
                # len 操作
                a = len(correct)
                print("len:" + str(a)) # 输出调试信息
                b = len(broken)                
                self.assertEqual(a, b) # 比较correct和broken的长度是否一致
            elif (operationNumber == 2):
                # getlast 操作
                 if len(correct)>0:
                    a=correct[-1]
                    b=broken.getLast()
                    self.assertEqual(a, b)
            elif (operationNumber == 3):
             #__getitem__ 操作
                length = len(correct)   # 获取列表长度
                if length == 0:  # 如果长度为 0，跳过 __getitem__ 测试
                    print("__getitem__ 跳过测试（列表为空）")
                    continue
                index = random.randint(0, len(correct)-1)
                a = correct[index]
                b = broken[index]
                self.assertEqual(a, b, f"__getitem__({index})操作结果不一致")
            else:
                if len(correct)>0:
                    a=correct.pop()
                    b=broken.pop()
                    self.assertEqual(a, b)

if __name__ == '__main__':
    unittest.main()    
    # 把TestCase交给TestRunner，并打印结果到结果栏（也可以写入文件）， 并且可以在unittest.main()中加入verbosity=0/1/2（数字表示log详细程度）