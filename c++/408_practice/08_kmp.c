#include <stdio.h>
#include <string.h>
#include <stdbool.h>

#define MAXLEN 255

/* 定长顺序串：ch[0] 不用，字符从 ch[1] 开始存，length 是真实长度 */
typedef struct {
    char ch[MAXLEN];
    int length;
} SString;

/* ==================================================================
 *  以下 4 个函数由你实现（王道写法）
 * ================================================================== */

/* 1. 朴素（暴力）匹配
 *    返回 T 在 S 中第一次出现的位置（1 基），找不到返回 0 */
int Index(SString S, SString T) {
    int i = 1, j = 1;
    while (i <= S.length && j <= T.length) {
        if (S.ch[i] == T.ch[j]) {       /* 当前字符相等，两个指针一起走 */
            ++i;
            ++j;
        } else {                        /* 失配：i 回到本轮起点的下一位，j 回 1 */
            i = i - j + 2;
            j = 1;
        }
    }
    if (j > T.length) return i - T.length;   /* 模式串走完，匹配成功 */
    else return 0;
}

/* 2. 求 next 数组
 *    下标 1..T.length，规定 next[1] = 0 */
void get_next(SString T, int next[]) {
    int i = 1, j = 0;                   /* i 扫模式串，j 是已匹配的前缀长度 */
    next[1] = 0;
    while (i < T.length) {
        if (j == 0 || T.ch[i] == T.ch[j]) {   /* j==0：回到头，只能前进 */
            ++i;
            ++j;
            next[i] = j;
        } else {
            j = next[j];                /* 失配：前缀回退，不动物理位置 i */
        }
    }
}

/* 3. 求 nextval 数组（next 的优化版） */
void get_nextval(SString T, int nextval[]) {
    int i = 1, j = 0;
    nextval[1] = 0;
    while (i < T.length) {
        if (j == 0 || T.ch[i] == T.ch[j]) {
            ++i;
            ++j;
            if (T.ch[i] != T.ch[j])     /* 跳过去那个字符和当前不同，跳了有意义 */
                nextval[i] = j;
            else                        /* 跳过去还是同一个字符，必然再失配，继续继承 */
                nextval[i] = nextval[j];
        } else {
            j = nextval[j];
        }
    }
}

/* 4. KMP 匹配
 *    用上面的 next 数组，返回首次出现位置（1 基），找不到返回 0 */
int Index_KMP(SString S, SString T, int next[]) {
    int i = 1, j = 1;
    while (i <= S.length && j <= T.length) {
        if (j == 0 || S.ch[i] == T.ch[j]) {   /* 相等或 j 归零，一起前进 */
            ++i;
            ++j;
        } else {
            j = next[j];                /* 失配只回退模式串，主串指针 i 不动 */
        }
    }
    if (j > T.length) return i - T.length;
    else return 0;
}

/* ==================================================================
 *  以下为测试代码，不用改
 * ================================================================== */

/* 从 C 字符串构造 SString（1 基） */
SString BuildString(const char *s) {
    SString T;
    T.length = (int)strlen(s);
    T.ch[0] = '\0';
    for (int i = 1; i <= T.length; i++) T.ch[i] = s[i - 1];
    return T;
}

/* 打印 int 数组的 [lo, hi] 段 */
void PrintRange(const int a[], int lo, int hi) {
    for (int i = lo; i <= hi; i++) printf("%3d", a[i]);
    printf("\n");
}

/* 逐元素比较 a[lo..hi] 与 b[lo..hi] */
bool EqualRange(const int a[], const int b[], int lo, int hi) {
    for (int i = lo; i <= hi; i++)
        if (a[i] != b[i]) return false;
    return true;
}

/* 校验 next / nextval，期望值数组下标从 1 开始，[0] 填 0 占位 */
void TestNext(const char *pat, const int expNext[], const int expNextval[]) {
    SString T = BuildString(pat);
    int next[MAXLEN], nextval[MAXLEN];
    get_next(T, next);
    get_nextval(T, nextval);

    printf("== 模式串 \"%s\" (length=%d) ==\n", pat, T.length);
    printf("next    : "); PrintRange(next, 1, T.length);
    printf("期望    : "); PrintRange(expNext, 1, T.length);
    printf("          → %s\n", EqualRange(next, expNext, 1, T.length) ? "PASS" : "FAIL");
    printf("nextval : "); PrintRange(nextval, 1, T.length);
    printf("期望    : "); PrintRange(expNextval, 1, T.length);
    printf("          → %s\n\n", EqualRange(nextval, expNextval, 1, T.length) ? "PASS" : "FAIL");
}

/* 暴力 与 KMP 结果对照 */
void TestMatch(const char *s, const char *t) {
    SString S = BuildString(s), T = BuildString(t);
    int next[MAXLEN];
    get_next(T, next);
    int r1 = Index(S, T);
    int r2 = Index_KMP(S, T, next);
    printf("S=\"%s\"  T=\"%s\"  → 暴力=%d  KMP=%d  %s\n",
           s, t, r1, r2, (r1 == r2) ? "PASS" : "FAIL");
}

int main(void) {
    /* ---------- 第一组：next / nextval 校验 ---------- */
    int e1next[]    = {0, 0, 1, 1, 2, 2, 3};       /* abaabc */
    int e1nextval[] = {0, 0, 1, 0, 2, 1, 3};

    int e2next[]    = {0, 0, 1, 1, 1, 2};          /* abcac */
    int e2nextval[] = {0, 0, 1, 1, 0, 2};

    int e3next[]    = {0, 0, 1, 1, 1, 2, 1};       /* google */
    int e3nextval[] = {0, 0, 1, 1, 0, 2, 1};

    TestNext("abaabc", e1next, e1nextval);
    TestNext("abcac",  e2next, e2nextval);
    TestNext("google", e3next, e3nextval);

    /* ---------- 第二组：暴力 vs KMP 匹配位置 ---------- */
    printf("---- 匹配位置对照 ----\n");
    TestMatch("ababcabcacbab", "abcac");   /* 期望 6 */
    TestMatch("aaaaab", "aab");            /* 期望 4 */
    TestMatch("abcdef", "xyz");            /* 期望 0（找不到） */
    TestMatch("hello", "hello");           /* 期望 1（完全相同） */
    TestMatch("abc", "abcdef");            /* 期望 0（模式串更长） */

    return 0;
}
