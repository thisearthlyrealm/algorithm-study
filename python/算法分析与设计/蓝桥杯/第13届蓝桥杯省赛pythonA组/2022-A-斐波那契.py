def count_fib_last_seven(max_i):
    if max_i < 3:
        return 0
    
    # 初始化：f(1)=1, f(2)=1
    a, b = 1, 1
    ans = 0
    
    # 从 i=3 开始遍历
    for i in range(3, max_i + 1):
        # 计算当前项的个位
        c = (a + b) % 10
        
        # 如果末位是7，答案+1
        if c == 7:
            ans += 1
        
        # 滚动更新：a 变成前一项，b 变成当前项
        a, b = b, c
    
    return ans

# 题目要求的范围
target = 202202011201
result = count_fib_last_seven(target)
print(result)