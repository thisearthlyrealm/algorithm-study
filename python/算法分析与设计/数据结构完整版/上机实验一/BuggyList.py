# 本实验BuggyList.py和test_BuggyList.py旨在了解和练习随机单元测试以及数组列表的扩容与缩容。
# 作者：Jush Hug、郭艳(guoyan49@cug.edu.cn) 日期：2024-11-12
class BuggyList:
    # 数组列表类
    # 示例：包含引用对象的元素：[6, 9, -1, 2, 0, 0, 0, 0]
    # 当前元素数量（size）：5
    # 当前数组容量：8

    # 数组列表遵循的不变式和操作说明包括：
    # items：用于存储列表元素的内部数组，其中 len(items) 表示数组的总容量。
    # size：表示数组列表中实际存储的元素数量。
    # __len__()：应始终返回当前的 size 值。
    # append(x)：在索引为 size 的位置添加新元素，并将 size 增加 1。
    # getLast()：返回位于索引 size - 1 的元素，即数组列表中的最后一个元素。
 
    def __init__(self, defaltcapacity = 2): # 创建一个空列表。       
        self.items = [None] * defaltcapacity  # 初始化列表的容量为defaltcapacity(默认值2)
        self.size = 0 # 初始化元素数量为0     
    
    def __len__(self): # 返回列表中的项数。       
        return self.size  
    
    def is_empty(self): # 判断列表空否，空列表返回True，否则返回False。       
        return self.size == 0    
    
    def is_full(self): # 判断列表满否，满返回True，否则返回False。       
        return self.size == len(self.items)
    
    def resize(self, capacity):
        # 将列表的内部数组调整为目标capacity容量。
        a = [None] * capacity  # 创建一个新的容量为capacity的列表
        for i in range(self.size): # 将旧列表的元素复制到新列表中
            a[i] = self.items[i]
        self.items = a # 更新内部数组引用
    
    def append(self,x):
        if self.is_full():
            # 当数组满时，扩容为当前容量的2倍
            self.resize(2 * len(self.items))
        self.items[self.size] = x
        self.size += 1 
    
    def getLast(self):
        # 返回列表表尾元素的引用。
        if not self.is_empty():
            return self.items[self.size - 1]
        else:
            return None # 如果列表为空，返回None
    
    def __getitem__(self, i):
        # 返回列表第i项(0 为表头)元素的引用。
        assert isinstance(i, int), '索引必须是整数'
        if i < 0: # 支持负数索引
            i += self.size
        if i < 0 or i >= self.size:
            return None   # 索引超出范围，返回None      
        return self.items[i]
    
    def pop(self):
        # 从列表尾部删除元素并返回被删除元素的引用。            
        # 检查是否需要缩容，并确保缩容后数组容量不会过小，以避免无限缩容。
        if ((self.size < len(self.items) // 4) and (len(self.items) > 2)):
            # 将容量缩减为当前容量的1/2，但不小于默认容量2
            new_capacity = max(2, len(self.items) // 2)
            self.resize(new_capacity)
        
        x = self.getLast() # 获取列表最后一个元素
        if x is not None:
            self.items[self.size - 1] = None  # 删除最后一个元素引用
            self.size -= 1 # 更新列表的元素数量
        return x