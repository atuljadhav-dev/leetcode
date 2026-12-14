# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        fast = head
        for _ in range(k - 1):
            fast = fast.next
            # find kth node from start
        first = fast  # store kth node
        last = head  # find last node
        while fast.next:
            fast = fast.next  # go until last node
            last = last.next  # go till last-k node i.e. ktyh node form end
        first.val, last.val = last.val, first.val  # swap nodes
        return head
        # curr=head
        # arr=[]
        # while curr:
        #     arr.append(curr.val)
        #     curr=curr.next
        # arr[k-1],arr[len(arr)-k]=arr[len(arr)-k],arr[k-1]
        # head=ListNode(0)
        # curr=head
        # for i in arr:
        #     curr.next=ListNode(i)
        #     curr=curr.next
        # return head.next
