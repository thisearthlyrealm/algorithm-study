#include <stdio.h>
#include <stdbool.h>

#define N 10
typedef int ElemType;

int Partition(ElemType A[], int low, int high) {
    ElemType pivot = A[low];
    while (low < high) {
        while (low < high && A[high] >= pivot) high--;
        A[low] = A[high];
        while (low < high && A[low]<=pivot) low++;
        A[high] = A[low];
    }
    A[low] = pivot;
    return low;
}

void QuickSort(ElemType A[], int low, int high) {
    if (low < high) {
        int pivotpos = Partition(A, low, high);
        QuickSort(A, low, pivotpos - 1);
        QuickSort(A, pivotpos + 1, high);
    }
}

void HeapAdjust(ElemType A[], int k, int len) {
    A[0] = A[k];
    for (int i = 2*k; i <= len ;i *= 2) {
        if (i < len && A[i] < A[i+1]) i++;
        if (A[0] >= A[i]) break;
        else {
            A[k] =A[i];
            k = i;
        }
    }
    A[k] = A[0];
}

void BuildMaxHeap(ElemType A[], int len) {
    for (int i =len / 2; i>0; i--) {
        HeapAdjust(A, i, len);
    }
}

void HeapSort(ElemType A[], int len) {
    BuildMaxHeap(A, len);
    for (int i = len; i>1; i--) {
        A[0] = A[i];
        A[i] = A[1];
        A[1] = A[0];
        HeapAdjust(A, 1, i-1);
    }
}
/* ---------- 以下为测试代码 ---------- */

/* 打印 A[1..len]，下标 0 不打印 */
void PrintArray(const char *tag, const ElemType A[], int len) {
    printf("%-10s", tag);
    for (int i = 1; i <= len; i++) printf("%3d", A[i]);
    printf("\n");
}

/* 非降序即为有序 */
bool IsSorted(const ElemType A[], int len) {
    for (int i = 1; i < len; i++)
        if (A[i] > A[i + 1]) return false;
    return true;
}

/* 两组结果逐元素比对，防止“全相等也能过有序检查”的假通过 */
bool SameArray(const ElemType A[], const ElemType B[], int len) {
    for (int i = 1; i <= len; i++)
        if (A[i] != B[i]) return false;
    return true;
}

void TestOne(const char *name, const ElemType src[], int len) {
    ElemType a[N + 1], b[N + 1];
    for (int i = 1; i <= len; i++) { a[i] = src[i]; b[i] = src[i]; }

    printf("== %s ==\n", name);
    PrintArray("原始:", src, len);

    QuickSort(a, 1, len);
    PrintArray("快排:", a, len);

    HeapSort(b, len);
    PrintArray("堆排:", b, len);

    printf("  有序=%s  两者一致=%s\n\n",
           IsSorted(a, len) && IsSorted(b, len) ? "yes" : "NO",
           SameArray(a, b, len) ? "yes" : "NO");
}

int main(void) {
    /* 下标 0 是哨兵/周转位，数据从 1 开始 */
    ElemType t1[N + 1] = {0, 49, 38, 65, 97, 76, 13, 27, 49, 55, 4};
    ElemType t2[]      = {0, 5};                  /* 单元素 */
    ElemType t3[]      = {0, 2, 1};               /* 逆序 */
    ElemType t4[]      = {0, 1, 2, 3, 4, 5, 6};   /* 已有序 */
    ElemType t5[]      = {0, 7, 7, 7, 7};         /* 全相等 */

    TestOne("王道例题", t1, N);
    TestOne("单元素",   t2, 1);
    TestOne("逆序",     t3, 2);
    TestOne("已有序",   t4, 6);
    TestOne("全相等",   t5, 4);

    return 0;
}
