#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

typedef int ElemType;
typedef struct LNode {
    ElemType data;
    struct LNode *next;
} LNode,*LiStack;

void InitStack(LiStack *S) {
    *S = NULL;
}

bool StackEmpty(const LiStack *S) {
    if (*S == NULL) return true;
    return false;
}

bool Push(LiStack *S, ElemType x) {
    LNode *s = (LNode *)malloc(sizeof(LNode));
    if (s == NULL) return false;
    s->data = x;
    s->next = *S;
    *S = s;
    return true;
}

bool Pop(LiStack *S, ElemType *x) {
    if (*S == NULL) return false;
    LNode *p = *S;
    *x = p->data;
    *S = p->next;
    free(p);
    return true;
}

bool GetTop(LiStack S, ElemType *x) {
    if (S == NULL) return false;
    *x = S->data;
    return true;
}

void PrintStack(LiStack S) {
    printf("stack=[");
    while (S != NULL) {
        printf("%d", S->data);
        if (S->next != NULL) printf(" -> ");
        S = S->next;
    }
    printf("]\n");
}

int main(void) {
    LiStack S;
    InitStack(&S);

    printf("== init ==\n");
    printf("empty? %s\n", StackEmpty(&S) ? "yes" : "no");

    printf("\n== push 1..10 (链栈没有容量上限) ==\n");
    for (int v = 1; v <= 10; v++) {
        bool ok = Push(&S, v);
        printf("push %-3d -> %-4s ", v, ok ? "ok" : "fail");
        PrintStack(S);
    }

    printf("\n== GetTop (只看不弹) ==\n");
    ElemType topVal = -1;
    bool topOk = GetTop(S, &topVal);
    printf("GetTop -> %-4s value=%d (expect ok, 10)\n", topOk ? "ok" : "fail", topVal);
    PrintStack(S);

    printf("\n== pop all (expect 10 down to 1) ==\n");
    ElemType e = -1;
    while (Pop(&S, &e)) {
        printf("pop  %-3d ", e);
        PrintStack(S);
    }
    printf("empty? %s\n", StackEmpty(&S) ? "yes" : "no");

    printf("\n== boundary: empty stack ==\n");
    printf("pop    -> %-4s (expect fail)\n", Pop(&S, &e) ? "ok" : "fail");
    printf("GetTop -> %-4s (expect fail)\n", GetTop(S, &e) ? "ok" : "fail");

    printf("\n== single node: push 1, pop 1, S must go back to NULL ==\n");
    Push(&S, 99);
    PrintStack(S);
    Pop(&S, &e);
    printf("e=%d, S is %s (expect NULL)\n", e, S == NULL ? "NULL" : "NOT NULL");

    return 0;
}

