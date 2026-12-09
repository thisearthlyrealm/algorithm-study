def simulate(seq):
    """
    严格按照题目规则模拟操作序列，返回最终星点数量
    :param seq: 操作字符串，如"01"
    :return: 最终星点cnt
    """
    cnt = 1
    end = 1
    for c in seq:
        if c == '0':
            cnt += end
            end *= 2
        else:
            cnt += (end - 1)
            end = end * 2 - 1
    return cnt


def find_min_solution(x):
    """
    找最小时间t和操作序列，严格对齐样例
    :param x: 目标星点
    :return: (t, seq)，无解返回(-1, "")
    """
    if x == 1:
        return (0, "")

    # 枚举最小t，从1开始，保证找到的第一个t就是最小的
    for t in range(1, 61):
        # 生成所有可能的k（抑制次数），从0到t，找到满足cnt=x的k
        for k in range(0, t + 1):
            # 构造序列：前(t-k)个0，后k个1（样例风格）
            seq = '0' * (t - k) + '1' * k
            cnt = simulate(seq)
            if cnt == x:
                return (t, seq)
            # 剪枝：cnt < x 时，继续增大k只会让cnt更小，直接break
            if cnt < x:
                break

    return (-1, "")


def main():
    """主函数：普通input输入，分板块处理"""
    T = int(input())
    for _ in range(T):
        x = int(input())
        t, seq = find_min_solution(x)
        if t == -1:
            print(-1)
        else:
            print(t)
            print(seq)


if __name__ == "__main__":
    main()