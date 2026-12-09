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
    ans=[]
    if not root:
        return []
    q=deque()
    q.append(root)
    while q:
        temp=[]
        for _ in range(len(q)):
            s=q.popleft()
            temp.append(s.val)
            if s.left:
                q.append(s.left)
            if s.right:
                q.append(s.right)
        ans.append(temp)
    return ans[::-1]
print(bfs(root))
ans=[]
def dfs(root,level,ans):
    if not root:
        return
    if len(ans)==level:
        ans.append([])
    ans[level].append(root.val)
    dfs(root.left,level+1,ans)
    dfs(root.right,level+1,ans)
    return ans[::-1]
print(dfs(root,0,ans))
