D = int(input())
for _ in range(D):
    T = input().strip()
    S = input().strip()
    res = -1
    if len(S) == len(T):
        if S[0] == T[0] and S[-1] == T[-1]:
            res = 0
            prev_diff = (S[0] != T[0])
            for i in range(1, len(S)):
                current_diff = (S[i] != T[i])
                if current_diff != prev_diff:
                    res += 1
                    prev_diff = current_diff
    print(res)