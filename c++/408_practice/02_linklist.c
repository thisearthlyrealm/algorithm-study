#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

typedef int ElemType;
typedef struct LNode {
    ElemType data;
    struct LNode *next;
} LNode, *LinkList;

bool InitList(LinkList *L) {
    *L = (LNode *)malloc(sizeof(LNode));
    if (*L == NULL) return false;
    (*L)->next = NULL;
    return true;
}

void PrintList(LinkList L) {
    LNode *p = L->next;
    while (p != NULL) {
        printf("%d", p->data);
        if (p->next != NULL) printf(" ");
        p = p->next;
    }
    printf("\n");
}

void List_TailInsert(LinkList *L, ElemType a[], int n) {
    *L = (LNode *)malloc(sizeof(LNode));
    if (*L == NULL) return;
    (*L)->next = NULL;

    LNode *r = *L;
    for (int i = 0; i < n; i++) {
        LNode *s = (LNode *)malloc(sizeof(LNode));
        if (s == NULL) return;
        s->data = a[i];
        r->next = s;
        r = s;
    }
    r->next = NULL;
}

/* 按位查找：返回第 i 个结点
 * 约定：i == 0 返回头结点；i < 1 或超出表长返回 NULL
 * 注意：参数是一级指针，因为只读，不修改头指针
 */
LNode *GetElem(LinkList L, int i) {
    if (i<0) return NULL;
    if (i==0) return L;
    int j=1;
    LNode *p=L->next;
    while (j<i && p!=NULL) {
        p=p->next;
        j++;
    }
    if (i==j) return p;
    return NULL;
}

/* 在第 i 个位置插入 e，成功返回 true
 * 参数是一级指针 —— 想一想为什么这里不需要 LinkList *
 */
bool ListInsert(LinkList L, int i, ElemType e) {
    if (i<1) return false;
    LNode *p = GetElem(L, i-1);
    if (p == NULL) return false;
    LNode *s = (LNode *)malloc(sizeof(LNode));
    s->data=e;
    s->next=p->next;
    p->next=s;
    return true;
}

/* 删除第 i 个结点，用 e 返回它的值，成功返回 true
 * 参数同样是一级指针 —— 想一想和 InitList 的区别
 */
bool ListDelete(LinkList L, int i, ElemType *e) {
    if (i < 1) return false;
    LNode *p = GetElem(L, i-1);
    if (p == NULL || p->next ==NULL) return false;
    LNode *q = p->next;
    *e = q->data;
    p->next = q->next;
    free(q);
    return true;
}

/* 就地逆置单链表，要求空间 O(1)，不许新建结点
 * 思路：头插法 —— 把结点逐个摘下，重新头插回 L 后面
 */
void Reverse(LinkList L) {
    LNode *p = L->next;
    L->next = NULL;
    while (p != NULL) {
        LNode *q = p->next;   // ① 先记住原链的下一个，摘下来之后就找不到了
        p->next = L->next;    // ② p 的后继 = 新链当前的第一个结点
        L->next = p;          // ③ 头结点改指向 p，p 成为新链第一个
        p = q;                // ④ 处理原链的下一个
    }
    // 全程没有 malloc、没有 free：
    // 结点还是原来那些，只是 next 的指向被倒了过来 → 空间 O(1)
}

int main(void) {
    LinkList L;
    ElemType a[] = {1, 2, 3, 4, 5};
    List_TailInsert(&L, a, 5);

    printf("original          : ");
    PrintList(L);

    printf("\n== GetElem ==\n");
    for (int i = 0; i <= 6; i++) {
        LNode *p = GetElem(L, i);
        if (p == NULL)
            printf("GetElem(%d) -> NULL\n", i);
        else
            printf("GetElem(%d) -> node %d\n", i, p->data);
    }

    printf("\n== ListInsert ==\n");
    printf("insert at 1  -> %s : ", ListInsert(L, 1, 0) ? "ok" : "fail");
    PrintList(L);
    printf("insert at 4  -> %s : ", ListInsert(L, 4, 99) ? "ok" : "fail");
    PrintList(L);
    printf("insert at n+1-> %s : ", ListInsert(L, 8, 6) ? "ok" : "fail");
    PrintList(L);
    printf("insert at 0  -> %s (expect fail)\n", ListInsert(L, 0, -1) ? "ok" : "fail");
    printf("insert at n+3-> %s (expect fail)\n", ListInsert(L, 11, -1) ? "ok" : "fail");

    printf("\n== ListDelete ==\n");
    ElemType e = -1;
    printf("delete at 1    -> %s", ListDelete(L, 1, &e) ? "ok" : "fail");
    printf(", e = %d : ", e); PrintList(L);
    printf("delete at 3    -> %s", ListDelete(L, 3, &e) ? "ok" : "fail");
    printf(", e = %d : ", e); PrintList(L);
    printf("delete at last -> %s", ListDelete(L, 6, &e) ? "ok" : "fail");
    printf(", e = %d : ", e); PrintList(L);
    printf("delete at 0    -> %s (expect fail)\n", ListDelete(L, 0, &e) ? "ok" : "fail");
    printf("delete at n+1  -> %s (expect fail)\n", ListDelete(L, 6, &e) ? "ok" : "fail");

    printf("\n== Reverse ==\n");
    printf("before: "); PrintList(L);
    Reverse(L);
    printf("after : "); PrintList(L);

    return 0;
}
