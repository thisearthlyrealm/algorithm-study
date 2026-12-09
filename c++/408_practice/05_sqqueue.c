#include <stdio.h>
#include <stdbool.h>

#define MaxSize 10
typedef int ElemType;

typedef struct {
    ElemType data[MaxSize];
    int front;
    int rear;
}SqQueue;

void InitQueue(SqQueue *Q) {
    Q->front = 0;
    Q->rear= 0 ;
}

bool QueueEmpty(const SqQueue *Q) {
    if (Q->front == Q->rear) return true;
    return false;
}

bool EnQueue(SqQueue *Q, ElemType x) {
    if ((Q->rear + 1) % MaxSize == Q->front) return false;
    Q->data[Q->rear] = x;
    Q->rear = (Q->rear + 1) % MaxSize;
    return true;
}

bool Dequeue(SqQueue *Q, ElemType *x) {
    if (Q->rear == Q->front) return false;
    *x = Q->data[Q->front];
    Q->front = (Q->front +1) % MaxSize;
    return true;
}

int QueueLength(const SqQueue *Q) {
    return (Q->rear - Q->front + MaxSize) % MaxSize;
}

void PrintQueue(const SqQueue *Q) {
    int len = QueueLength(Q);
    printf("front=%-2d rear=%-2d len=%-2d  [", Q->front, Q->rear, len);
    for (int i = 0; i < len; i++) {
        printf("%d", Q->data[(Q->front + i) % MaxSize]);
        if (i < len - 1) printf(", ");
    }
    printf("]\n");
}

int main(void) {
    SqQueue Q;
    InitQueue(&Q);

    printf("== init ==\n");
    printf("empty? %s\n", QueueEmpty(&Q) ? "yes" : "no");
    PrintQueue(&Q);

    printf("\n== enqueue 1..9 (容量 = MaxSize-1 = 9) ==\n");
    for (int v = 1; v <= 9; v++) {
        bool ok = EnQueue(&Q, v);
        printf("enq %-2d -> %-4s ", v, ok ? "ok" : "fail");
        PrintQueue(&Q);
    }

    printf("\n== boundary: 第 10 个 ==\n");
    bool ok = EnQueue(&Q, 10);
    printf("enq 10 -> %-4s (expect fail)\n", ok ? "ok" : "fail");
    PrintQueue(&Q);

    printf("\n== dequeue 3 (expect 1, 2, 3) ==\n");
    ElemType e = -1;
    for (int i = 0; i < 3; i++) {
        bool dok = Dequeue(&Q, &e);
        printf("deq    -> %-4s value=%-2d  ", dok ? "ok" : "fail", e);
        PrintQueue(&Q);
    }

    printf("\n== enqueue 11..13 (绕圈) ==\n");
    for (int v = 11; v <= 13; v++) {
        ok = EnQueue(&Q, v);
        printf("enq %-2d -> %-4s ", v, ok ? "ok" : "fail");
        PrintQueue(&Q);
    }

    printf("\n== drain (expect 4..9, 11, 12, 13) ==\n");
    while (Dequeue(&Q, &e))
        printf("%d ", e);
    printf("\nempty? %s\n", QueueEmpty(&Q) ? "yes" : "no");

    printf("\n== boundary: dequeue from empty ==\n");
    printf("deq -> %-4s (expect fail)\n", Dequeue(&Q, &e) ? "ok" : "fail");

    return 0;
}