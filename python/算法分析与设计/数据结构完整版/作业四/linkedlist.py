# 本实验旨在了解和练习存储键值对的双向循环链表的应用。
# 作者：郭艳(guoyan49@cug.edu.cn)
# 日期：2024-12-8
class Node :
    """ 双向链表的节点，用于存储键值对。包含前后指针。"""
    def __init__(self, key, value) -> None:
        #初始化一个双向链表的节点。#
        self.key=key # 节点的键
        self.value=value # 节点的值
        self.next= None # 指向下一个节点
        self.prior= None # 指向前一个节点

    def __str__(self) -> str:
        #节点的字符串表示，用于调试。
        return f"{self.key}: {self.value}"

class LinkedList:
    """ 支持键值对存储的双向循环链表，带头结点和表长缓存。"""
    def __init__(self):
        # 创建头节点，简化操作逻辑（例如空链表时的边界处理），头结点不存储实际数据。
        self._head = Node(None, None)
        self._head.next = self._head
        self._head.prior = self._head
        self._size = 0 # 链表中的元素数量

    def find(self, key):
        """查找指定键的节点。如果存在，返回节点；否则返回 None。"""
        if not self._head:
            return None
        current=self._head.next
        while current!=self._head:
            if current.key==key:
                return current
            current=current.next
        return None
        pass

    def add(self, key, value):
        """添加一个新的键值对到链表的头部。如果键已存在，则更新值。"""
        node=self.find(key)
        if node:
            node.value=value
            return
        new_node=Node(key,value)
        first_node=self._head.next
        new_node.next=first_node
        new_node.prior=self._head
        first_node.prior=new_node
        self._head.next=new_node
        self._size+=1
        pass

    def remove(self, key):
        """删除指定键的节点，返回对应的值。如果键不存在，返回None。"""
        node=self.find(key)
        if not node:
            return None
        value=node.value
        node.next.prior=node.prior
        node.prior.next=node.next
        self._size-=1
        return value
        pass

    def items(self):
        """返回链表中所有键值对的迭代器。"""
        items_lst=[]
        current=self._head.next
        while current!=self._head:
            key=current.key
            value=current.value
            items_lst.append((key,value))
            current=current.next
        return items_lst
        pass

    def keys(self):
        #返回链表中所有键的生成器。#
        for key, _ in self.items():
            yield key

    def values(self):
        #返回链表中所有值的生成器。#
        for _, value in self.items():
            yield value

    def __iter__(self):
        #实现链表的迭代器，默认迭代键。#
        return iter(self.keys())

    def size(self):
        #返回链表的大小#
        return self._size

    def __len__(self):
        #返回链表的元素数量。#
        return self.size()

    def is_empty(self):
        #判断链表是否为空#
        return self.size() == 0

    def __bool__(self):
        #链表的布尔值。非空返回 True，空链表返回 False。#
        return not self.is_empty()

    def __str__(self):
        #链表的字符串表示，用于调试。#
        return '[' +" ".join(f"{k}:{v}" for k, v in self.items())+ f'], size: {self.size()}'

    def clear(self):
        """清空链表并释放所有元素节点的引用，保留头结点。"""
        if self._head.next!=self._head:
            self._head.next=self._head
            self._head.prior=self._head
            self._size=0
        pass

    def destroy(self):
        # 销毁整个链表，包括头结点。#
        # 清空链表中的所有元素节点
        self.clear()

        # 断开头结点的自引用，解除循环引用，释放头结点
        if self._head:
            self._head.prior=self._head.next=None
            self._head=None
        self._size=0
