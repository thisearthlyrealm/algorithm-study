#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

typedef int ElemType;

typedef struct BiTNode {
    ElemType data;
    struct BiTNode *lchild, *rchild;
} BiTNode, *BiTree;

BiTree CreateTree(void) {
    ElemType x;
    scanf("%d", &x);
    if (x == -1) return NULL;
    BiTree T = (BiTree)malloc(sizeof(BiTNode));
    T->data = x;
    T->lchild = CreateTree();
    T->rchild = CreateTree();
    return T;
}

void PreOrder(const BiTNode *T) {
    if (T == NULL) return;
    printf("%d", T->data);
    PreOrder(T->lchild);
    PreOrder(T->rchild);
}

void InOrder(const BiTNode *T) {
    if (T == NULL) return;
    InOrder(T->lchild);
    printf("%d", T->data);
    InOrder(T->rchild);
}

void PostOrder(BiTree T) {
    if (T == NULL) return;
    PostOrder(T->lchild);
    PostOrder(T->rchild);
    printf("%d", T->data);
}

int TreeHeight(const BiTNode *T) {
    if (T == NULL) return 0;
    int left = TreeHeight(T->lchild);
    int right = TreeHeight(T->rchild);
    return (left > right ? left : right) + 1;
}

int CountNodes(const BiTNode *T) {
    if (T == NULL) return 0;
    int left = CountNodes(T->lchild);
    int right = CountNodes(T->rchild);
    return left + right + 1;
}

int CountLeaves(const BiTNode *T) {
    if (T == NULL) return 0;
    if (T->lchild == NULL && T->rchild == NULL) return 1;
    return CountLeaves(T->lchild) + CountLeaves(T->rchild);
}

void Check(const BiTNode *T, int idx, int *maxIdx, int *count) {
    if (T == NULL) return;
    (*count)++;
    if (idx > *maxIdx) *maxIdx = idx;
    Check(T->lchild, 2 * idx, maxIdx, count);
    Check(T->rchild, 2 * idx + 1, maxIdx, count);
}

bool IsComplete(const BiTNode *T) {
    int maxIdx = 0, count = 0;
    Check(T, 1, &maxIdx, &count);
    return maxIdx == count;
}
/* ---------- 以下为测试代码 ---------- */

/* 与 CreateTree 逻辑相同，但数据来自数组，便于自动测试 */
BiTree BuildFromArray(ElemType a[], int *pi) {
    ElemType x = a[(*pi)++];
    if (x == -1) return NULL;
    BiTree T = (BiTree)malloc(sizeof(BiTNode));
    T->data = x;
    T->lchild = BuildFromArray(a, pi);
    T->rchild = BuildFromArray(a, pi);
    return T;
}

/* 括号表示法：1(2(#,4),3)，# 表示空子树 */
void PrintTree(BiTree T) {
    if (T == NULL) { printf("#"); return; }
    printf("%d", T->data);
    if (T->lchild != NULL || T->rchild != NULL) {
        printf("(");
        PrintTree(T->lchild);
        printf(",");
        PrintTree(T->rchild);
        printf(")");
    }
}

void FreeTree(BiTree T) {
    if (T == NULL) return;
    FreeTree(T->lchild);
    FreeTree(T->rchild);
    free(T);
}

void TestOne(const char *name, ElemType a[], int n) {
    (void)n;
    int idx = 0;
    BiTree T = BuildFromArray(a, &idx);

    printf("== %s ==\n", name);
    printf("tree  : "); PrintTree(T); printf("\n");
    printf("pre   : "); PreOrder(T);  printf("\n");
    printf("in    : "); InOrder(T);   printf("\n");
    printf("post  : "); PostOrder(T); printf("\n");
    printf("height: %d\n", TreeHeight(T));
    printf("nodes : %d\n", CountNodes(T));
    printf("leaves: %d\n", CountLeaves(T));
    printf("complete: %s\n\n", IsComplete(T) ? "yes" : "no");

    FreeTree(T);
}

int main(void) {
    ElemType t1[] = {1, 2, -1, 4, -1, -1, 3, -1, -1};
    ElemType t2[] = {1, 2, 3, -1, -1, 4, -1, -1, 5, -1, -1};
    ElemType t3[] = {1, -1, -1};
    ElemType t4[] = {-1};
    ElemType t5[] = {1, 2, 3, -1, -1, 4, -1, -1, -1};   /* 1(2(3,4),#) 根只有左孩子 */

    TestOne("三层树",     t1, 9);
    TestOne("满一点的树", t2, 11);
    TestOne("单结点",     t3, 3);
    TestOne("空树",       t4, 1);
    TestOne("单孩子结点", t5, 9);

    return 0;
}