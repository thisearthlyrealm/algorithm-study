import collections
board=[['A','B','C','E'],['S','F','C','S'],['A','D','E','E']]
word="ABCB"
m=len(board)
n=len(board[0])
board_cnt=collections.Counter(c for row in board for c in row)
if not board_cnt>=collections.Counter(word):
    print(False)
    exit()
if board_cnt[word[-1]]<board_cnt[word[0]]:
    word=word[::-1]
def dfs(i,j,k):
    directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
    if not 0<=i<m and 0<=j<n:
        return False
    if board[i][j]!=word[k]:
        return False
    if k==len(word)-1:
        return True
    board[i][j]=''
    for di,dj in directions:
        ni=i+di
        nj=j+dj
        if dfs(ni,nj,k+1):
            return True
    board[i][j]=word[k]
    return False
print(any(dfs(i, j, 0) for i in range(m) for j in range(n)))
"""
def dfs(board,i,j,word):
    directions=[[1,0],[0,1],[-1,0],[0,-1]]
    if len(word)==0:
        return True
    if i<0 or i>=m or j<0 or j>=n or board[i][j]!=word[0]:
        return False
    temp=board[i][j]
    board[i][j]='#'
    for di,dj in directions:
        ni=i+di
        nj=j+dj
        if dfs(board,ni,nj,word[1:]):
            return True
    board[i][j]=temp
    return False
for i in range(m):
    for j in range(n):
        if dfs(board,i,j,word):
            print(True)
            exit()
print(False)
"""
