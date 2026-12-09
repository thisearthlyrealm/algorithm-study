import collections
class TreeNode:
    def __init__(self,val=0,left=None,right=None,next=None):
        self.val=val
        self.left=left
        self.right=right
        self.next=next
root=TreeNode(1)
node2=TreeNode(2)
node3=TreeNode(3)
node4=TreeNode(4)
node5=TreeNode(5)
node6=TreeNode(6)
node7=TreeNode(7)
root.left=node2
root.right=node3
node2.left=node4
node2.right=node5
node3.left=node6
node3.right=node7
queue=collections.deque()
if not root:
    print([])
ans=[]
queue.append(root)
while queue:
    size=len(queue)
    for i in range(len(queue)):
        node=queue.popleft()
        if i<size-1:
            node.next=queue[0]
        ans.append(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
print(ans)


