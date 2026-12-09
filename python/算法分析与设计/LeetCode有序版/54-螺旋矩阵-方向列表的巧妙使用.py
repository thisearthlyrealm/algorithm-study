import numpy as np
matrix=[[1,2,3],[4,5,6],[7,8,9]]
def Spiral_Matrix(matrix):
    m=len(matrix)
    n=len(matrix[0])
    inf=float('inf')
    ans=[]
    matrix=np.array(matrix)
    matrix_exp=np.array([[inf]*(n+2) for _ in range(m+2)])
    matrix_exp[1:1+m,1:1+n]=matrix
    directions=[(0,1), (1,0), (0,-1), (-1,0)]
    d=0
    i,j=1,1
    for _ in range(m*n):
        ans.append(int(matrix_exp[i,j]))
        matrix_exp[i,j]=inf
        ni=i+directions[d][0]
        nj=j+directions[d][1]
        if matrix_exp[ni, nj]==inf:
            d=(d+1)%4
            ni=i+directions[d][0]
            nj=j+directions[d][1]
        i,j=ni,nj
    return ans
print(Spiral_Matrix(matrix))