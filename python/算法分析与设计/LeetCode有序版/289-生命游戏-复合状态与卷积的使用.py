import numpy as np
board1=[[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
board2=[[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
def composite_state(board):         #复合状态
    ans=board.copy()
    m=len(board)
    n=len(board[0])
    directions=[[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1],[0,-1],[1,-1]]
    for i in range(m):
        for j in range(n):
            live_count=0
            for di,dj in directions:
                ni=i+di
                nj=j+dj
                if 0<=ni<m and 0<=nj<n and abs(board[ni][nj])==1:
                    live_count+=1
            if board[i][j]==1:
                if live_count<2 or live_count>3:
                    board[i][j]=-1
            else:
                if live_count==3:
                    board[i][j]=2
    for i in range(m):
        for j in range(n):
            if board[i][j]==-1:
                board[i][j]=0
            if board[i][j]==2:
                board[i][j]=1
    return board
print(composite_state(board1))
def convolution_kernel(board):      #卷积核方法
    m=len(board)
    n=len(board[0])
    board_exp=np.array([[0]*(n+2) for _ in range(m+2)])
    board_exp[1:1+m,1:1+n]=np.array(board)
    kernel=np.array([[1,1,1],
                     [1,0,1],
                     [1,1,1]])
    for i in range(1,m+1):
        for j in range(1,n+1):
            temp_sum=np.sum(kernel*board_exp[i-1:i+2,j-1:j+2])
            if board_exp[i,j]==1:
                if temp_sum<2 or temp_sum>3:
                    board[i-1][j-1]=0
            else:
                if temp_sum==3:
                    board[i-1][j-1]=1
    return board
print(convolution_kernel(board2))