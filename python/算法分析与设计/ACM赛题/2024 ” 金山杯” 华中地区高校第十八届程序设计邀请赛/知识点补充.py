from collections import deque
"""
一、
排列交换次数的本质:寻找循环节的个数，最少交换次数=总数-循环节个数
随机排序逆序对的期望：E=C(n,2)/2=n(n-1)/2/2=n(n-1)/4
随机排列第K大期望：E=(n+1)×(n−k+1)/(k+1)
"""
def min_swap(arr):
    n=len(arr)
    visited=[False]*n
    cycle=0
    for i in range(n):
        if not visited[i] and arr[i]!=i+1:
            cycle+=1
            j=i
            while not visited[j]:
                visited[j]=True
                j=arr[j]-1
    return n-cycle
"""
二、
卡特兰数的主要运用：作为一个数学公式，求问题：
1.括号匹配：n个左括号和n个右括号，组成合法括号序列一共有多少种。
2.栈的出栈序列：从1-n的数，按顺序入栈，随机出栈，不同的出栈序列总数。
3.二叉树计数：一共有n个节点，结构不同的满二叉树数量。
4.凸多边形三角划分：用不相交的对角线分割三角形，划分方式总数。
5.网格路径问题：从（0,0）到（n,n），向右向上，不过对角线的路径总数。
6，手拉手问题：n 个人围成一圈，两两握手，握手线条互不相交的方案数。
简化的递推公式：C[n+1]=(2*(2*n+1)/(n+2))*C[n],无大数，无逆元。
"""
def get_catalan(n):
    MOD=998244353
    def qpow(a,b):#快速幂计算方法
        res=1
        while b:
            if b&1:
                res=res*a%MOD
            a=a*a%MOD
            b>>=1
        return res
    def get_fact(n):
        max_2n=2*n
        fact=[1]*(max_2n+1)
        for i in range(1,max_2n+1):
            fact[i]=fact[i-1]*i%MOD
        return fact
    def get_inv_fact(n):
        fact=get_fact(n)
        max_2n=2*n
        inv_fact=[1]*(max_2n+1)
        inv_fact[max_2n]=qpow(fact[max_2n],MOD-2)
        for i in range(max_2n-1,-1,-1):
            inv_fact[i]=inv_fact[i+1]*(i+1)%MOD
        return inv_fact
    fact=get_fact(n)
    inv_fact=get_inv_fact(n)
    ans=fact[2*n]*inv_fact[n]%MOD
    ans=ans*inv_fact[n]%MOD
    ans=ans*qpow(n+1,MOD-2)%MOD  #C(n)=(2n)!/[(n+1)*n!*n!]
    return ans
"""
三、矩阵快速幂求解
1.求超大项斐波那契数列。
2.所有的线性递推数列。
3.求快速幂+动态规划。
"""
def fib(n):
    MOD=10**9+7
    def mat_mul(a,b):
        res=[[0]*2 for _ in range(2)]
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    res[i][j]=(res[i][j]+a[i][k]*b[k][j])%MOD
        return res
    def mat_qpow(mat,power):
        res=[[1,0],[0,1]]
        while power:
            if power&1:
                res=mat_mul(res,mat)
            mat=mat_mul(mat,mat)
            power>>1
        return res
    def pisano_period(m):#用来对斐波那契数列的各种变值取模
        a,b=0,1
        period=0
        while True:
            a,b=b,(a+b)%m
            period+=1
            if a==0 and b==1:
                return period
    if n==0:
        return 0
    base=[[1,1],[1,0]]
    mat=mat_qpow(base,n-1)
    return mat[0][0]%MOD
"""
四、
(1)欧拉函数：求1-n中与n互质的数、
(2)莫比乌斯函数：
(3)整除分块：
"""
def euler_phi_1(n):
    res=n
    i=2
    while i<n:
        if n%i==0:
            res=res//i*(i-1)
            while n%i==0:
                n//=i
        i+=1
    if n>1:
        res=res//n*(n-1)
    return res
def mobius_2(max_n):
    mu=[1]*(max_n+1)
    vis=[False]*(max_n+1)
    prime=[]
    for i in range(2,max_n+1):
        if not vis[i]:
            prime.append(i)
            mu[i]=-1
        for p in prime:
            if i*p>max_n:
                break
            vis[i*p]=True
            if i%p==0:
                mu[i*p]=0
                break
            mu[i*p]=mu[i]*mu[p]
    return mu
def divide_block_3(n):
    res=0
    l=1
    while l<=n:
        r=n//(n//1)
        res+=(r-l+1)*(n//1)
        l=r+1
    return res
"""
二分图:判断一个网络/关系/结构
能不能安全地分成两类,且同类之间不冲突。
"""
def is_bipartite(graph):
    n=len(graph)
    color=[-1]*n
    q=deque()
    for i in range(n):
        if color[i]==-1:
            q.append(i)
            color[i]=0
            while q:
                u=q.pop()
                for v in graph[u]:
                    if color[v]==-1:
                        color[v]=color[u]^1
                        q.append(v)
                    elif color[v]==color[u]:
                        return False
    return True
"""
斯特林数：子集划分
"""
def stirling(n,k):
    dp=[[0]*(k+1) for _ in range(n+1)]
    for i in range(1,n+1):
        dp[i][1]=1
        dp[i][i]=1
    for i in range(2,n+1):
        for j in range(2,min(i,k)+1):
            dp[i][j]=j*dp[i-1][j]+dp[i-1][j-1]
    return dp[n][k]