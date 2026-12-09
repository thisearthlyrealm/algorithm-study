#include <stdio.h>
#include <stdbool.h>

#define MaxSize 10
typedef int ElemType;

typedef struct {
    ElemType data[MaxSize];
    int length;
} SqList;

void InitList(SqList *L) {
    L->length = 0;
}

/* 在第 i 个位置插入 e，成功返回 true */
bool ListInsert(SqList *L, int i, ElemType e) {
    if (i<=0|| i>L->length+1) return false;
    if (L->length==MaxSize) return false;
    for (int j=L->length;j>=i;j--) {
        L->data[j]=L->data[j-1];
    }
    L->data[i-1]=e;
    L->length++;
    return true;
}

/* 删除第 i 个元素，用 e 返回其值，成功返回 true */
bool ListDelete(SqList *L, int i, ElemType *e) {
    if (i<1 || i>L->length) return false;
    *e=L->data[i-1];
    for (int j=i;j<L->length;j++) {
        L->data[j-1]=L->data[j];
    }
    L->length--;
    return true;
}

void PrintList(const SqList *L) {
    printf("length=%d  data=[", L->length);
    for (int k = 0; k < L->length; k++) {
        printf("%d", L->data[k]);
        if (k < L->length - 1) printf(", ");
    }
    printf("]\n");
}

int main(void) {
    SqList L;
    InitList(&L);

    printf("== init ==\n");
    PrintList(&L);

    printf("\n== insert 1..5 at tail ==\n");
    for (int v = 1; v <= 5; v++) {
        bool ok = ListInsert(&L, v, v * 10);
        printf("insert pos %d -> %s  ", v, ok ? "ok" : "fail");
        PrintList(&L);
    }

    printf("\n== boundary tests ==\n");
    printf("i=0        -> %s (expect fail)\n", ListInsert(&L, 0, 99) ? "ok" : "fail");
    printf("i=n+2      -> %s (expect fail)\n", ListInsert(&L, L.length + 2, 99) ? "ok" : "fail");
    printf("i=n+1      -> %s (expect ok)\n", ListInsert(&L, L.length + 1, 99) ? "ok" : "fail");
    PrintList(&L);

    printf("\n== delete ==\n");
    ElemType e = -1;
    if (ListDelete(&L, 3, &e)) printf("deleted element 3: %d\n", e);
    PrintList(&L);
    printf("delete invalid pos -> %s (expect fail)\n", ListDelete(&L, L.length + 1, &e) ? "ok" : "fail");

    printf("\n== more delete cases ==\n");
    printf("delete last        -> %s  ", ListDelete(&L, L.length, &e) ? "ok" : "fail");
    printf("e=%d\n", e);
    PrintList(&L);
    printf("delete first       -> %s  ", ListDelete(&L, 1, &e) ? "ok" : "fail");
    printf("e=%d\n", e);
    PrintList(&L);

    SqList E;
    InitList(&E);
    printf("delete from empty  -> %s (expect fail)\n", ListDelete(&E, 1, &e) ? "ok" : "fail");

    return 0;
}
