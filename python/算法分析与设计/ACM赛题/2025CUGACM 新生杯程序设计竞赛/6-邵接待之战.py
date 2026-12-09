from collections import deque

def main():
    # 输入：HP1(我方血量上限), SP1(我方混乱上限), HP2(邵血量上限), SP2(邵混乱上限)
    HP1, SP1_MAX, HP2, SP2_MAX = map(int, input().split())
    # 初始状态：血量、混乱值都是满的
    sp1 = SP1_MAX
    sp2 = SP2_MAX
    R = int(input())
    # 崩溃状态标记
    stun_me = False
    stun_enemy = False

    for _ in range(R):
        if HP1 <= 0 or HP2 <= 0:
            break
        # 处理一回合，返回更新后的状态
        HP1, sp1, HP2, sp2, stun_me, stun_enemy = process_round(
            HP1, sp1, HP2, sp2, SP1_MAX, SP2_MAX, stun_me, stun_enemy
        )
    print(HP1, HP2)


def process_round(hp1, sp1, hp2, sp2, SP1_MAX, SP2_MAX, stun_me, stun_enemy):
    k1, k2 = 0, 0
    q1 = deque()
    q2 = deque()

    # ========== 1. 获取行动：崩溃状态跳过获取 ==========
    if not stun_me and not stun_enemy:
        k1, k2 = map(int, input().split())
        # 读我方行动
        for _ in range(k1):
            typ, c = input().split()
            c = int(c)
            if c > 0:
                q1.append((typ, c))
        # 读邵的行动
        for _ in range(k2):
            typ, c = input().split()
            c = int(c)
            if c > 0:
                q2.append((typ, c))

    # ========== 2. 对抗循环（核心修复：补全队列空逻辑） ==========
    while True:
        # 提前终止：任意一方血量为0
        if hp1 <= 0 or hp2 <= 0:
            break

        e1 = len(q1) == 0  # 我方队列空
        e2 = len(q2) == 0  # 邵队列空
        # 检查剩余是否有Attack
        has_attack1 = any(t == "Attack" for t, _ in q1)
        has_attack2 = any(t == "Attack" for t, _ in q2)

        # 对抗结束条件：一方空 且 另一方无Attack
        if e1 and not has_attack2:
            break
        if e2 and not has_attack1:
            break

        # ========== 一方队列空，处理剩余Attack ==========
        if e1:
            t2, c2 = q2.popleft()
            if t2 == "Attack":
                hp1 = max(0, hp1 - c2)
                sp1 = max(0, sp1 - c2)
            continue
        if e2:
            t1, c1 = q1.popleft()
            if t1 == "Attack":
                hp2 = max(0, hp2 - c1)
                sp2 = max(0, sp2 - c1)
            continue

        # ========== 双方都有行动，一一对应对抗 ==========
        typ1, c1 = q1.popleft()
        typ2, c2 = q2.popleft()

        # ------------------------------
        # 1. Attack vs Attack
        # ------------------------------
        if typ1 == "Attack" and typ2 == "Attack":
            if c1 > c2:
                hp2 = max(0, hp2 - c1)
                sp2 = max(0, sp2 - c1)
            elif c1 < c2:
                hp1 = max(0, hp1 - c2)
                sp1 = max(0, sp1 - c2)

        # ------------------------------
        # 2. Attack vs Defence
        # ------------------------------
        elif typ1 == "Attack" and typ2 == "Defence":
            if c1 > c2:
                diff = c1 - c2
                hp2 = max(0, hp2 - diff)
                sp2 = max(0, sp2 - diff)
            elif c1 < c2:
                diff = c2 - c1
                sp1 = max(0, sp1 - diff)

        # ------------------------------
        # 3. Attack vs Hide（修复：混乱伤害是减，不是加）
        # ------------------------------
        elif typ1 == "Attack" and typ2 == "Hide":
            if c1 > c2:
                hp2 = max(0, hp2 - c1)
                sp2 = max(0, sp2 - c1)
            else:
                # 我方攻击点 ≤ 对方闪避点：对方恢复闪避点的混乱值（不超上限）
                sp2 = min(SP2_MAX, sp2 + c2)
                q2.appendleft((typ2, c2))

        # ------------------------------
        # 4. Defence vs Attack
        # ------------------------------
        elif typ1 == "Defence" and typ2 == "Attack":
            if c2 > c1:
                diff = c2 - c1
                sp1 = max(0, sp1 - diff)
            elif c2 < c1:
                diff = c1 - c2
                hp2 = max(0, hp2 - diff)
                sp2 = max(0, sp2 - diff)

        # ------------------------------
        # 5. Defence vs Defence（修复：混乱伤害是减，不是加）
        # ------------------------------
        elif typ1 == "Defence" and typ2 == "Defence":
            if c1 > c2:
                sp2 = max(0, sp2 - c1)
            elif c1 < c2:
                sp1 = max(0, sp1 - c2)

        # ------------------------------
        # 6. Defence vs Hide
        # ------------------------------
        elif typ1 == "Defence" and typ2 == "Hide":
            if c1 > c2:
                sp2 = max(0, sp2 - c1)
            else:
                sp2 = min(SP2_MAX, sp2 + c2)
                q2.appendleft((typ2, c2))

        # ------------------------------
        # 7. Hide vs Attack
        # ------------------------------
        elif typ1 == "Hide" and typ2 == "Attack":
            if c2 > c1:
                sp1 = min(SP1_MAX, sp1 + c1)
                q1.appendleft((typ1, c1))
            else:
                hp2 = max(0, hp2 - c1)
                sp2 = max(0, sp2 - c1)

        # ------------------------------
        # 8. Hide vs Defence
        # ------------------------------
        elif typ1 == "Hide" and typ2 == "Defence":
            if c2 > c1:
                sp1 = min(SP1_MAX, sp1 + c1)
                q1.appendleft((typ1, c1))
            else:
                sp2 = max(0, sp2 - c2)

        # ------------------------------
        # 9. Hide vs Hide（修复：不扣血！只恢复混乱）
        # ------------------------------
        elif typ1 == "Hide" and typ2 == "Hide":
            if c1 > c2:
                sp1 = min(SP1_MAX, sp1 + c1)
                q1.appendleft((typ1, c1))
            elif c1 < c2:
                sp2 = min(SP2_MAX, sp2 + c2)
                q2.appendleft((typ2, c2))

        # ========== 3. 崩溃判定（修复：混乱为0才崩溃） ==========
        if sp1 == 0 and not stun_me:
            stun_me = True
            q1.clear()
            break
        if sp2 == 0 and not stun_enemy:
            stun_enemy = True
            q2.clear()
            break

    # ========== 4. 回合结束：崩溃状态恢复混乱至上限 ==========
    if stun_me:
        sp1 = SP1_MAX
        stun_me = False
    if stun_enemy:
        sp2 = SP2_MAX
        stun_enemy = False

    return hp1, sp1, hp2, sp2, stun_me, stun_enemy


if __name__ == "__main__":
    main()