from collections import deque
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
def bfs(root):
    if not root:
        return
    ans=[]
    q=deque()
    q.append(root)
    while q:
        temp=[]
        for _ in range(len(q)):
            node=q.popleft()
            temp.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        ans.append(temp)
    return ans
print(bfs(root))
ans=[]
def dfs(root,index,ans):
    if not root:
        return
    if index==len(ans):
        ans.append([])
    ans[index].append(root.val)
    dfs(root.left,index+1,ans)
    dfs(root.right,index+1,ans)
dfs(root,0,ans)
print(ans)