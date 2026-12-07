# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        arr1 = []
        arr2 = []
        arr3 = []
        while l1 != None and l2 != None:
            arr1.append(l1.val)
            l1 = l1.next
            arr2.append(l2.val)
            l2 = l2.next

        while l1!= None:
            arr1.append(l1.val)
            l1 = l1.next
        
        while l2!= None:
            arr2.append(l2.val)
            l2 = l2.next
            

        carry = 0
        for i in range(max(len(arr1), len(arr2))):
            if len(arr1) > i and len(arr2) > i:
                val = arr1[i] + arr2[i] + carry
            elif len(arr1) <= i:
                val = arr2[i] + carry
            else:
                val = arr1[i] + carry

            carry = val // 10
            arr3.append(val%10)
        
        if carry != 0:
            arr3.append(carry)
        
        start = ListNode()
        p = start
        for i in range(len(arr3)):
            node = ListNode(arr3[i])
            p.next = node
            p = p.next
        
        return start.next



        