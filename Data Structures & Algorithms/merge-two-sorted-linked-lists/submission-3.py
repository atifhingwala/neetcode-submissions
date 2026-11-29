# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 == None and list2 == None:
            return None
        nodes = []
        while (list1 and list2):
            if list1.val <= list2.val:
                nodes.append(list1)
                list1 = list1.next
            else:
                nodes.append(list2)
                list2 = list2.next
            
        while list1:
            nodes.append(list1)
            list1 = list1.next
        while list2:
            nodes.append(list2)
            list2 = list2.next
        
        for i in range(len(nodes)-1):
            nodes[i].next = nodes[i+1]

        return nodes[0]
            
        
