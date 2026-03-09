#include <iostream>
#include <vector>
#include <climits>

struct ListNode
{
   int value;
   ListNode* next;
   ListNode() : value(INT_MIN), next(nullptr) {}
   ListNode(int v) : value(v), next(nullptr) {}
   ListNode(int v, ListNode* next) : value(v), next(next) {}
   ListNode(const std::vector<int>& values)
   {
      if (values.empty())
      {
         value = INT_MIN;
      }
      else
      {
         value = values[0];
      }
      next = nullptr;
      ListNode* it = this;
      for (size_t i = 1; i < values.size(); ++i)
      {
         it->next = new ListNode(values[i]);
         it = it->next;
      }
   }

   ~ListNode()
   {
      delete next;
   }
};

std::ostream& operator<<(std::ostream& os, ListNode* node)
{
   ListNode* n = node;
   if (n == nullptr) return os;
   while (n->next != nullptr)
   {
      os << n->value << " -> ";
      n = n->next;
   }

   if (n != nullptr)
   {
      os << n->value;
   }

   return os;
}

ListNode* merge(ListNode* list1, ListNode* list2)
{
   ListNode* merged_list = new ListNode();
   ListNode* ptr = merged_list;
   ListNode** chosen = nullptr;

   // assuming that values of nodes are possitive and only situation that node has a value INT_MIN is when it was created as ListNode()
   // or when it is created as ListNode(vector v) where v is empty and this happens when n is entered as 0
   if (list1->value == INT_MIN) list1 = nullptr;
   if (list2->value == INT_MIN) list2 = nullptr;
   if (list1 == nullptr && list2 == nullptr) return nullptr;

   // finding wich list has the head that will be the head of merged list
   if (list1 != nullptr && list2 != nullptr){
      if (list1->value < list2->value) chosen = &list1;
      else chosen = &list2;
   }
   else if (list1 != nullptr) chosen = &list1;
   else if (list2 != nullptr) chosen = &list2;
   
   // setting the head of merged list
   if (chosen != nullptr){
      ptr->value = (*chosen)->value;
      *chosen = (*chosen)->next;
   }

   // both lists have not used nodes
   while (list1 != nullptr && list2 != nullptr){
      if (list1->value < list2->value) chosen = &list1;
      else chosen = &list2;
      ptr->next = new ListNode((*chosen)->value);
      ptr = ptr->next;
      *chosen = (*chosen)->next;
   }

   // only one list has nodes that are not used - chosing that list
   if (list1 != nullptr) chosen = &list1;
   else chosen = &list2;
   while (*(chosen) != nullptr){
      ptr->next = new ListNode((*chosen)->value);
      ptr = ptr->next;
      *chosen = (*chosen)->next;
   }

   return merged_list;
}

int main()
{
   int n1;
   std::cin >> n1;
   std::vector<int> vec1;
   for (int i = 0; i < n1; ++i)
   {
      int value;
      std::cin >> value;
      vec1.push_back(value);
   }

   int n2;
   std::cin >> n2;
   std::vector<int> vec2;
   for (int i = 0; i < n2; ++i)
   {
      int value;
      std::cin >> value;
      vec2.push_back(value);
   }

   ListNode* list1 = new ListNode(vec1);
   ListNode* list2 = new ListNode(vec2);

   ListNode* result = merge(list1, list2);

   std::cout << result << std::endl;

   delete list1;
   delete list2;
   delete result;

   return 0;
}