#include <iostream>

class Node{
    public:
        int value;
        Node* next;
};

class Queue{
    public:
        Node* head;

        // prints values of all enqueued elements
        void print_queue(){
            Node* curr = head;
            while (curr != NULL){
                std::cout << curr->value << " ";
                curr = curr->next;
            }
            std::cout << std::endl;
        }
};

int main(){
    Queue q;
    Node n1 = {1, NULL};
    Node n2 = {2, NULL};
    Node n3 = {3, NULL};
    n1.next = &n2;
    n2.next = &n3;
    q.head = &n1;
    q.print_queue();
    return 0;
}