#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>

typedef int ElemType;

typedef struct BSTNode {
    ElemType key;
    struct BSTNode *lchild, *rchild;
} BSTNode, *BSTree;

/* 1. 查找 */

BSTNode *BST_Search(BSTree T, ElemType key) {
    if (T == NULL) return NULL;
    if (T->key == key) return T;
    if (key < T->key) {
        return BST_Search(T->lchild, key);
    }else {
        return BST_Search(T->rchild, key);
    }
}

/* 2. 插入 */
int BST_Insert(BSTree *T, ElemType k) {
    if (*T == NULL) {
        *T = (BSTNode*)malloc(sizeof(BSTNode));
        (*T)->key = k;
        (*T)->lchild = (*T)->rchild = NULL;
        return 1;
    }
    if (k == (*T)->key) return 0;
    if (k < (*T)->key) {
        return BST_Insert(&(*T)->lchild, k);
    }else {
        return BST_Insert(&(*T)->rchild, k);
    }
}
/* 3. 构造 */
void Creat_BST(BSTree *T, ElemType str[], int n) {
    *T = NULL;
    for (int i=0; i<n; i++) {
        BST_Insert(T, str[i]);
    }
}

/* 4. 删除 */
int BST_Delete(BSTree *T, ElemType key) {
    if (*T == NULL) return 0;

    if (key == (*T)->key) {
        if ((*T)->lchild == NULL) {
            BSTNode *q = *T;
            *T = (*T)->rchild;
            free(q);
        } else if ((*T)->rchild == NULL) {
            BSTNode *q = *T;
            *T = (*T)->lchild;
            free(q);
        } else {
            BSTNode *s = (*T)->rchild;
            while (s->lchild != NULL)
                s = s->lchild;
            (*T)->key = s->key;
            BST_Delete(&(*T)->rchild, s->key);
        }
        return 1;
    }
    if (key < (*T)->key)
        return BST_Delete(&(*T)->lchild, key);
    else
        return BST_Delete(&(*T)->rchild, key);
}
