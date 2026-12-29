# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1 and list2 : 
            return list2 

        if not list2 and list1 : 
            return list1 

        if not list1 and not list2 : 
            return None 
        
        flag = False

        newHead = ListNode()
        newHeadPointer = newHead
        nextNode = None
        L1 = list1 
        L2 = list2 

        while L1 or L2 : 
            if not flag :
                if L1.val <= L2.val : 
                    newHead.val = L1.val 
                    L1 = L1.next 
                else : 
                    newHead.val = L2.val 
                    L2 = L2.next 
                flag = True
                continue 

            if not L1 : 
                while L2 : 
                    temp = ListNode(L2.val) 
                    newHeadPointer.next = temp 
                    newHeadPointer = newHeadPointer.next
                    L2 = L2.next
                break

            if not L2 : 
                while L1 :
                    temp = ListNode(L1.val)
                    newHeadPointer.next = temp 
                    newHeadPointer = newHeadPointer.next 
                    L1 = L1.next 
                break
            
            if L1.val <= L2.val : 
                nextNode = ListNode(L1.val)
                L1 = L1.next 
            
            elif L2.val <= L1.val :
                nextNode = ListNode(L2.val) 
                L2 = L2.next

            newHeadPointer.next = nextNode
            newHeadPointer = newHeadPointer.next 
        return newHead

            
