# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        # to summarize i need to merge each sorted array using the merge sort algoithm basically. to do this i check the list if there is more than 1 node in the array i run a merge on that linked list node. and then update the list. Eventually leaving us with 1 linked list node to return

        # first the edge case of empty list or none list
        if not lists or len(lists)==0:
            return None

        while len(lists)>1:
            mergedLists = []

            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i+1] if (i+1) < len(lists) else None

                mergedLists.append(self.mergeLists(l1,l2))
            lists = mergedLists
        
        return lists[0]

    def mergeLists(self, l1, l2):
        # ill do in a sec
        dummy = ListNode()
        tail = dummy

        while l1 and l2:
            if l1.val<l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next
        
        if l1:
            tail.next = l1
        if l2:
            tail.next = l2
        return dummy.next
        