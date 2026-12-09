class Node:
    def __init__(self,val=0,neighbor=None):
        self.val=val
        self.neighbor=neighbor if neighbor else None
ans={}
def dfs(node):
    if not node:
        return
    if node in ans:
        return ans[node]
    clone=Node(node.val,[])
    ans[node]=clone
    for n in node.neighbor:
        clone.neighbor.append(dfs(n))
    return clone
adjList = [[2,4],[1,3],[2,4],[1,3]]
print(dfs(Node()))