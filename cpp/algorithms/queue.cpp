#include <stdio.h>
#include <stdlib.h>

struct node {
    int value = 0;
    struct node* next = NULL;
};

struct queue {
    struct node* head = NULL;
};

void print_queue(struct queue* q);

void enqueue(struct queue* q, int val);

void dequeue(struct queue* q);

int main(){
    struct queue q;
    enqueue(&q, 1);
    enqueue(&q, 2);
    enqueue(&q, 3);
    enqueue(&q, 6);
    enqueue(&q, 7);
    print_queue(&q);
    dequeue(&q);
    print_queue(&q);
    return 0;
}

void print_queue(struct queue* q){
    struct node* curr = q->head;
    while (curr != NULL){
        printf("%d ", curr->value);
        curr = curr->next;
    }
    printf("\n");
}

void enqueue(struct queue* q, int val){
    struct node* n = (struct node*)malloc(sizeof(struct node));
    n->value = val;
    n->next = NULL;
    struct node* curr = q->head;
    if (curr == NULL)
        q->head = n;
    else{
        while (curr->next != NULL)
            curr = curr->next;
        curr->next = n;
    }
}

void dequeue(struct queue* q){
    struct node* old_head = q->head;
    q->head = old_head->next;
    free(old_head);
}