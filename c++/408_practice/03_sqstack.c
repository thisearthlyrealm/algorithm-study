#include <stdio.h>
#include <stdbool.h>

#define MaxSize 10
typedef int ElemType;
typedef struct{
    ElemType data[MaxSize];
    int top;
} SqStack;

void InitStack(SqStack *S) {
    S->top = -1;
}

bool StackEmpty(const SqStack *S) {
    if (S->top == -1) {
        return true;
    }
    return false;
}

bool Push(SqStack *S, ElemType x) {
    if (S->top == MaxSize-1) {
        return false;
    }
    S->data[++S->top] = x;
    return true;
}

bool Pop(SqStack *S, ElemType *x) {
    if (StackEmpty(S)) return false;
    *x = S->data[S->top];
    S->top--;
    return true;
}

bool GetTop(const SqStack *S, ElemType *x) {
    if (StackEmpty(S)) return false;
    *x = S->data[S->top];
    return true;
}

void PrintStack(const SqStack *S) {
    printf("top=%-2d  stack=[", S->top);
    for (int k = 0; k <= S->top; k++) {
        printf("%d", S->data[k]);
        if (k < S->top) printf(", ");
    }
    printf("]\n");
}

int main(void) {
    SqStack S;
    InitStack(&S);

    printf("== init ==\n");
    printf("empty? %s\n", StackEmpty(&S) ? "yes" : "no");
    PrintStack(&S);

    printf("\n== push 10..100 (10 elements, exactly full) ==\n");
    for (int v = 1; v <= 10; v++) {
        bool ok = Push(&S, v * 10);
        printf("push %-3d -> %-4s  ", v * 10, ok ? "ok" : "fail");
        PrintStack(&S);
    }

    printf("\n== boundary: push when full ==\n");
    printf("push 110 -> %-4s (expect fail)\n", Push(&S, 110) ? "ok" : "fail");
    PrintStack(&S);

    printf("\n== GetTop (values must not change the stack) ==\n");
    ElemType topVal = -1;
    bool topOk = GetTop(&S, &topVal);          // 先调用，再打印
    printf("GetTop   -> %-4s value=%d (expect ok, 100)\n",
           topOk ? "ok" : "fail", topVal);
    PrintStack(&S);

    printf("\n== pop all (expect 100 down to 10) ==\n");
    ElemType e = -1;
    while (Pop(&S, &e)) {
        printf("pop  %-3d  ", e);
        PrintStack(&S);
    }
    printf("empty? %s\n", StackEmpty(&S) ? "yes" : "no");

    printf("\n== boundary: pop / GetTop on empty stack ==\n");
    printf("pop      -> %-4s (expect fail)\n", Pop(&S, &e) ? "ok" : "fail");
    printf("GetTop   -> %-4s (expect fail)\n", GetTop(&S, &e) ? "ok" : "fail");

    return 0;
}