import collections
class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
root=TreeNode(3)
node9=TreeNode(9)
node20=TreeNode(20)
node15=TreeNode(15)
node7=TreeNode(7)
root.left=node9
root.right=node20
node20.left=node15
node20.right=node7
ans=[]
if not root:
    print([])
ans=[]
queue=collections.deque()
queue.append(root)
while queue:
    temp=[]
    for _ in range(len(queue)):
        node=queue.popleft()
        temp.append(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    ans.append(temp)
print(ans[::-1])