from collections import deque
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
ans=[]
def bfs(root,ans):
    if not root:
        return
    q=deque()
    q.append(root)
    while q:
        size=len(q)
        for i in range(size):
            node=q.popleft()
            ans.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
            if i<size-1:
                node.next=q[0]
    return ans
print(bfs(root,ans))