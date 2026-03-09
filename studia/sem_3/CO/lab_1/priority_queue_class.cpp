#include <iostream>
#include <vector>

class pair{
    public:
        int v;
        int p;
        pair(int value, int priority){
            v = value;
            p = priority;
        }
};

class pq{
    public:
        void enqueue(pair item){
            arr.push_back(item);
            n++;
            heapify();
        }

        pair dequeue(){
            pair item = arr[0];
            arr.erase(arr.begin());
            n--;
            heapify();
            return item;
        }

        void print(){
            for (int i=0; i<n; i++){
                std::cout << "(" << arr[i].v << ", " << arr[i].p << "), ";
            }
            std::cout << std::endl;
        }

    private:
        std::vector<pair> arr = {};
        int n = 0;
        
        void heapify(){
            for (int i=n-1; i>=0; i--){
                sift_down(i);
            }
        }

        void sift_down(int idx){
            int lchild = 2*idx + 1;
            int rchild = 2*idx + 2;

            // only one child
            if (lchild == n-1){
                if (arr[lchild].p > arr[idx].p){
                    swap(lchild, idx);
                    sift_down(lchild);
                }
            }

            // two children
            else if (lchild < n-1){
                if (arr[rchild].p >= arr[lchild].p && arr[rchild].p > arr[idx].p){
                    swap(rchild, idx);
                    sift_down(rchild);
                }

                else if (arr[lchild].p > arr[rchild].p && arr[lchild].p > arr[idx].p){
                    swap(lchild, idx);
                    sift_down(lchild);
                }
            }
        }

        void swap(int i, int j){
            pair tmp = arr[i];
            arr[i] = arr[j];
            arr[j] = tmp;
        }

};

int main(){
    pq queue;
    pair item = {1, 5};
    queue.enqueue(item);
    item = {2, 3};
    queue.enqueue(item);
    item = {3, 6};
    queue.enqueue(item);
    item = {4, 1};
    queue.enqueue(item);
    item = {9, 6};
    queue.enqueue(item);
    item = {2, 9};
    queue.enqueue(item);
    item = {4, 5};
    queue.enqueue(item);
    item = {5, 3};
    queue.enqueue(item);
    item = {2, 8};
    queue.enqueue(item);
    
    for (int i=0; i<10; i++){
        pair x = queue.dequeue();
        std::cout << "(" << x.v << ", " << x.p << "), ";
    }
    std::cout << std::endl;

    return 0;
}